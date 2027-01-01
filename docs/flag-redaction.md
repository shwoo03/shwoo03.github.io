# Flag redaction before publication

All posts, drafts and public attachments must omit CTF flag values. Notion is
the source document and stays unchanged. Redaction affects the blog export.

`tools/notion_import.py` sanitizes text and downloaded images in its hidden
staging directory before replacing a post. Images are decoded, flattened to
opaque RGB, painted with solid rectangles and re-encoded without source
metadata. CSS blur, HTML overlays and hidden original copies are prohibited.

## Local setup

Use the `uv` launcher through the project wrapper. It selects Python 3.12,
installs the pinned OCR requirements and keeps its environment, models,
UV_CACHE_DIR, TMPDIR and downloaded runtimes inside this repository:

```sh
tools/notion-post-python tools/notion_import.py '<notion-url>'
tools/notion-post-python tools/flag_redaction.py --apply
python3 tools/flag_redaction.py --check
```

If `uv` is unavailable, stop and report the missing prerequisite. Missing OCR dependencies,
unreadable images, unsupported public media and unreviewed changed images block
publication. After a production build also run:

```sh
python3 tools/flag_redaction.py --check --site _site
```

`tools/flag-redaction-manifest.json` records the SHA-256 of each processed image,
the detector version, dimensions and rectangle count; it contains no flags or
OCR transcripts. The check command requires exact byte matches, so replacing an
image with its original invalidates its approval. CI checks source and built
output before uploading a Pages artifact. `tools/test.sh` runs the same gates.
Bundled theme icons are also reviewed and recorded by their exact built bytes;
an unexpected replacement blocks the built-site check.

The local Git configuration uses `core.hooksPath=.githooks`. Its pre-commit hook
exports the staged index to an ignored project-local temporary directory and
runs the same gate there. An unmasked staged version cannot borrow approval
from a sanitized working-tree version. Never use `--no-verify` to bypass it.
On a new checkout, configure this hook before publishing; integrate with an
existing custom hook rather than replacing it without review.

## Detection and review

The detector masks bare 32-character hexadecimal flags in text, explicit
`HTB{...}` / `flag{...}` values, and matching OCR lines. URLs, Notion IDs and
format examples such as `flag{...}` are preserved. OCR additionally checks
nearly hexadecimal tokens in CTF screenshots to tolerate recognition errors.
Ordinary web-lab screenshots retain unrelated session cookies and identifiers;
explicit wrapped flags are still masked there. Each detected image
line is masked in full, with padding, and OCR runs again after redaction.

OCR is imperfect. Before committing, visually inspect flag-result screenshots
and the changed-image preview, including repeated flags elsewhere in a screen.
Nonstandard flags require a detector update or an explicit, permanent pixel
redaction followed by review. Never add an exception just to pass a build.

This removes values from the current tree and deployment. Existing Git history,
previous deployments and third-party caches are not rewritten or purged.

## Reuse decision (2027-01-01)

Live GitHub API checks ranked release freshness first, then commit activity,
then adoption. No upstream source was copied.

| Candidate | Latest release | Last push | Stars | License | Decision |
| --- | --- | --- | ---: | --- | --- |
| [RapidOCR](https://github.com/RapidAI/RapidOCR) | v3.10.1, 2026-12-08 | 2027-01-01 | 8,975 | Apache-2.0 | Reuse CPU OCR, bundled ONNX models; small project-specific adapter. |
| [Presidio](https://github.com/data-privacy-stack/presidio) | 2.2.366, 2026-10-27 | 2026-12-31 | 12,986 | MIT | Reject: PII analysis and additional OCR setup exceed this flag-only task. |
| [EasyOCR](https://github.com/JaidedAI/EasyOCR) | v1.7.2, 2024-09-24 | 2026-11-13 | 30,260 | Apache-2.0 | Reject: older release and heavier PyTorch runtime. |

Pinned wheels are installed separately; no OCR model or runtime is committed or
served by Jekyll. Maintain with fixture tests and a full image rescan when the
detector or OCR version changes. If RapidOCR becomes unsuitable, replace only
the OCR adapter and invalidate all image approvals. Preserve permanent masks.
