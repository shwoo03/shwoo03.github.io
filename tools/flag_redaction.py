#!/usr/bin/env python3
"""Permanently redact CTF flags and fail publication on unreviewed image bytes."""

import argparse
import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "tools/flag-redaction-manifest.json"
VERSION = "3:rapidocr-3.10.1"
MASK = "[FLAG REDACTED]"
HEX = re.compile(r"(?<![\w/-])[a-fA-F0-9]{32}(?![\w/-])")
WRAPPED = re.compile(r"(?i)\b(?:HTB|flag|CTF)\{([^{}\r\n]+)\}")
URL = re.compile(r"(?:https?://|/assets/)[^\s<>\"']+")
RASTER = {".png", ".jpg", ".jpeg", ".webp"}
TEXT = {".md", ".html", ".txt", ".json", ".xml", ".svg", ".csv",
        ".py", ".sh", ".sql", ".yaml", ".yml", ".log", ".c", ".php"}
UNSUPPORTED = {".gif", ".pdf", ".mp4", ".webm", ".zip", ".avif", ".tiff", ".bmp"}
_engine = None


def project_path(path):
    path = Path(path).resolve()
    if not path.is_relative_to(ROOT):
        raise ValueError(f"Path leaves project: {path}")
    return path


def split_header(text):
    if text.startswith("---\n") and "\n---\n" in text[4:]:
        end = text.index("\n---\n", 4) + 5
        return text[:end], text[end:]
    return "", text


def redact_text(text):
    """Preserve export metadata/URLs; mask visible values, including HTML entities."""
    header, body = split_header(text)
    def replace_part(part):
        decoded, offsets, cursor = [], [], 0
        for entity in re.finditer(r"&(?:#[xX][0-9a-fA-F]+|#[0-9]+|[A-Za-z]+);", part):
            decoded.extend(part[cursor:entity.start()])
            offsets.extend((i, i + 1) for i in range(cursor, entity.start()))
            value = html.unescape(entity[0])
            decoded.extend(value)
            offsets.extend([(entity.start(), entity.end())] * len(value))
            cursor = entity.end()
        decoded.extend(part[cursor:])
        offsets.extend((i, i + 1) for i in range(cursor, len(part)))
        decoded = "".join(decoded)
        matches = list(HEX.finditer(decoded)) + [m for m in WRAPPED.finditer(decoded)
            if m[1].strip().lower() not in {"...", "…", "redacted", "[redacted]"}]
        intervals = sorted((offsets[m.start()][0], offsets[m.end() - 1][1]) for m in matches)
        merged = []
        for start, end in intervals:
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(end, merged[-1][1])
            else:
                merged.append([start, end])
        for start, end in reversed(merged):
            part = part[:start] + MASK + part[end:]
        return part
    parts, start = [], 0
    for match in URL.finditer(body):
        parts.extend([replace_part(body[start:match.start()]), match[0]])
        start = match.end()
    parts.append(replace_part(body[start:]))
    result = "".join(parts)
    safe_header = "".join(line if line.startswith(("notion_id:", "notion_url:"))
                          else replace_part(line) for line in header.splitlines(keepends=True))
    return safe_header + result


def suspicious_line(text, ctf=True):
    if not ctf:
        return any(m[1].strip().lower() not in {"...", "…", "redacted", "[redacted]"}
                   for m in WRAPPED.finditer(text))
    if HEX.search(text) or redact_text(text) != text:
        return True
    # OCR may insert spaces or confuse 0/O, 1/l/I and 5/S in a hex flag.
    for token in re.findall(r"[A-Za-z0-9]+", text):
        if 28 <= len(token) <= 36:
            fraction = sum(c in "0123456789abcdefABCDEFoOlLiIsS" for c in token) / len(token)
            if fraction >= 0.9:
                return True
    compact = re.sub(r"\s+", "", text)
    return bool(re.fullmatch(r"[a-fA-F0-9]{32}", compact))


def engine():
    global _engine
    if _engine is None:
        import rapidocr
        from rapidocr import RapidOCR
        models = Path(rapidocr.__file__).parent / "models"
        params = {"Global.log_level": "error", "Global.text_score": 0.25,
                  "EngineConfig.onnxruntime.intra_op_num_threads": 2,
                  "EngineConfig.onnxruntime.inter_op_num_threads": 1,
                  "Global.model_root_dir": str(project_path(ROOT / ".cache/flag-redaction/models"))}
        for key, name in [("Det", "PP-OCRv6_det_small.onnx"),
                          ("Rec", "PP-OCRv6_rec_small.onnx"),
                          ("Cls", "ch_ppocr_mobile_v2.0_cls_mobile.onnx")]:
            model = models / name
            if not model.is_file():
                raise RuntimeError(f"Bundled OCR model missing: {name}")
            params[f"{key}.model_path"] = str(model)
        _engine = RapidOCR(params=params)
    return _engine


def flag_boxes(image, ctf=True):
    import numpy as np
    result = engine()(np.asarray(image)[:, :, ::-1].copy())
    if result.boxes is None:
        return []
    return [box for box, text in zip(result.boxes, result.txts) if suspicious_line(text, ctf)]


def sanitize_image(path, ctf=True):
    from PIL import Image, ImageDraw, ImageOps
    path = project_path(path)
    with Image.open(path) as source:
        if getattr(source, "n_frames", 1) != 1:
            raise RuntimeError(f"Animated image needs manual redaction: {path.name}")
        rgba = ImageOps.exif_transpose(source).convert("RGBA")
        image = Image.new("RGB", rgba.size, "white")
        image.paste(rgba, mask=rgba.getchannel("A"))
        metadata_flag = any(redact_text(str(value)) != str(value) for value in source.info.values())
        hidden_pixels = source.mode in {"RGBA", "LA", "P"}
    rectangles = []
    for _ in range(3):
        boxes = flag_boxes(image, ctf)
        if not boxes:
            break
        draw = ImageDraw.Draw(image)
        for box in boxes:
            xs, ys = [float(p[0]) for p in box], [float(p[1]) for p in box]
            pad = max(4, round((max(ys) - min(ys)) * 0.2))
            rect = [max(0, int(min(xs)) - pad), max(0, int(min(ys)) - pad),
                    min(image.width - 1, int(max(xs)) + pad),
                    min(image.height - 1, int(max(ys)) + pad)]
            draw.rectangle(rect, fill="black")
            rectangles.append(rect)
    else:
        raise RuntimeError(f"Flag remains after redaction: {path.name}")
    if rectangles or metadata_flag or hidden_pixels:
        # Fresh opaque image: no original pixels under an alpha layer or metadata.
        clean = Image.frombytes("RGB", image.size, image.tobytes())
        clean.save(path)
        # Verify the actual re-encoded file, not just the in-memory candidate.
        with Image.open(path) as saved:
            if flag_boxes(saved.convert("RGB"), ctf):
                raise RuntimeError(f"Flag remains in saved image: {path.name}")
    return {"sha256": digest(path), "size": list(image.size),
            "rectangles": rectangles, "detector": VERSION, "ctf": ctf}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_manifest():
    if not MANIFEST.exists():
        return {}
    data = json.loads(MANIFEST.read_text())
    return data.get("images", {}) if data.get("version") == VERSION else {}


def save_manifest(images):
    project_path(MANIFEST).write_text(json.dumps(
        {"version": VERSION, "images": dict(sorted(images.items()))}, indent=2) + "\n")


def prepare_import(content, stage, asset_dir):
    """Sanitize hidden staging bytes before the importer publishes any file."""
    entries = {}
    for path in sorted(project_path(stage).rglob("*")):
        path = project_path(path)
        if not path.is_file():
            continue
        target = project_path(Path(asset_dir) / path.relative_to(stage))
        if path.suffix.lower() in RASTER:
            entries[str(target.relative_to(ROOT))] = sanitize_image(path, is_ctf(content))
        elif path.suffix.lower() in TEXT:
            path.write_text(redact_text(path.read_text(encoding="utf-8")), encoding="utf-8")
        else:
            raise RuntimeError(f"Unreviewed attachment type: {path.name}")
    return redact_text(content), entries


def register_import(entries):
    images = load_manifest()
    images.update(entries)
    save_manifest(images)


def public_files(site=None):
    if site:
        return sorted(p for p in project_path(site).rglob("*") if p.is_file())
    roots = [ROOT / d for d in ("_posts", "_drafts", "_tabs", "assets")]
    files = [p for folder in roots if folder.exists() for p in folder.rglob("*") if p.is_file()]
    files += [p for p in ROOT.iterdir() if p.is_file() and p.suffix in {".html", ".md"}
              and p.name not in {"AGENTS.md", "CLAUDE.md", "README.md"}]
    return sorted(files)


def is_ctf(content):
    return bool(re.search(r"Hack The Box|(?i:submit.{0,60}flag|HTB\{)", content))


def ctf_asset_paths():
    from urllib.parse import unquote
    paths = set()
    for folder in (ROOT / "_posts", ROOT / "_drafts"):
        if not folder.exists():
            continue
        for post in folder.glob("*.md"):
            content = post.read_text(encoding="utf-8")
            if is_ctf(content):
                paths.update(unquote(m) for m in re.findall(r"/assets/[^\s)\"'<>]+", content))
    return paths


def run(apply=False, site=None):
    images = load_manifest()
    ctf_paths = ctf_asset_paths()
    errors, texts, scanned, changed = [], 0, 0, 0
    for original in public_files(site):
        path = project_path(original)
        key_path = ROOT / path.relative_to(project_path(site)) if site else path
        key = str(key_path.relative_to(ROOT))
        suffix = path.suffix.lower()
        if suffix in TEXT:
            content = path.read_text(encoding="utf-8")
            clean = redact_text(content)
            if clean != content:
                if apply:
                    path.write_text(clean, encoding="utf-8")
                    texts += 1
                else:
                    errors.append(f"Unmasked text: {path.relative_to(ROOT)}")
            if not site and re.search(r'!\[[^\]]*\]\(https?://|<img\b[^>]*src=[\"\x27]https?://', content):
                errors.append(f"Remote image bypasses pixel review: {path.relative_to(ROOT)}")
            if not site:
                from urllib.parse import unquote
                for ref in re.findall(r'/assets/[^\s)\"\x27<>]+', content):
                    if not project_path(ROOT / unquote(ref.lstrip("/"))).is_file():
                        errors.append(f"Missing public asset referenced by {path.relative_to(ROOT)}")
        elif suffix in RASTER:
            entry = images.get(key, {})
            ctf = "/" + key in ctf_paths
            if (entry.get("sha256") != digest(path) or entry.get("detector") != VERSION
                    or entry.get("ctf") != ctf):
                if apply:
                    entry = sanitize_image(path, ctf)
                    images[key] = entry
                    scanned += 1
                    changed += bool(entry["rectangles"])
                    print(f"OCR {scanned}: {key} (masked regions: {len(entry['rectangles'])})", flush=True)
                    save_manifest(images)
                else:
                    errors.append(f"Unreviewed/changed image: {key}")
        elif suffix in UNSUPPORTED:
            errors.append(f"Unsupported public media needs review: {key}")
        elif key.startswith("assets/img/notion/"):
            errors.append(f"Unknown attachment needs review: {key}")
    if apply:
        save_manifest(images)
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Flag gate: {len(errors)} errors; text files masked: {texts}; "
          f"images scanned: {scanned}; images masked: {changed}")
    return 1 if errors else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--apply", action="store_true")
    parser.add_argument("--site", help="Check the built Jekyll tree too")
    args = parser.parse_args()
    if args.apply and args.site:
        parser.error("Apply to source files, never only the built site")
    raise SystemExit(run(args.apply, args.site))


if __name__ == "__main__":
    main()
