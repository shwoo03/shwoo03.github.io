---
name: notion-post
description: Publish a Notion page to this blog. Use when the user gives a Notion link and asks to show it locally ("로컬에서 띄워줘", "미리보기"), asks for changes to an imported post, or says "push 해줘" to publish it. Imports with tools/notion_import.py, serves a local preview, and commits/pushes only on explicit request.
---

# Notion → blog

The user never runs these commands. You import, preview, fix and, only when asked, push.
Every shell step that touches Ruby needs `export PATH="/opt/homebrew/opt/ruby@3.4/bin:$PATH"`
(system Ruby 4.0 cannot build Chirpy).

## 1. Preview — "이 링크 로컬에서 띄워줘"

1. **Token.** Check `[ -n "$NOTION_TOKEN" ]`. If it is missing, stop and ask the user to add
   `export NOTION_TOKEN=ntn_...` to `~/.zshrc` with a text editor (not in chat, not via `!`).
   Never print, echo or store the token.
2. **Import.**

   ```sh
   tools/notion-post-python tools/notion_import.py "<notion link>"
   ```

   Pass options only when the user asked for them: `--draft`, `--slug <ascii-name>`,
   `--categories "a,b"`, `--tags "a,b"`, `--date "YYYY-MM-DD HH:MM"`.
   Note the post path and the attachment folder printed at the end, plus any `⚠️` warnings.
   - 401/404 errors: the integration is not connected to the page. Tell the user to open the
     page → `···` → 연결(Connections) → add the integration.
3. **Serve.** If nothing is listening on port 4000 (`lsof -iTCP:4000 -sTCP:LISTEN`), start the
   server in the background:

   ```sh
   bundle exec jekyll s -l -H 127.0.0.1 -P 4000
   ```

   If it is already running, reuse it; it regenerates on file changes.
   If gems are missing, run `bundle install` first.
4. **Check.** The URL is `http://127.0.0.1:4000/posts/<slug>/`, where `<slug>` is the post
   filename without the date prefix and `.md` (percent-encode Korean). Confirm it returns 200
   with `curl`. When browser tools are available, take a quick look at the page (light and dark)
   for broken images or layout.
5. **Report** to the user in Korean: the local URL, the post title, attachment count, and every
   importer warning with what it means (e.g. an unsupported block was skipped, a bookmark
   preview could not be fetched). Then wait for review.

## 2. Fix requests

- Content changes belong in Notion. After the user edits Notion, re-run the same import command;
  it overwrites the post in place (front matter values the user set by hand and Notion lacks,
  such as tags or categories, are kept).
- Front matter tweaks (title, tags, categories, date, slug) can be passed as importer options or
  edited directly in the post file.
- Hand edits to the post *body* are lost on the next import. If the user wants a body change
  that Notion cannot express, edit the file and tell them that re-importing will undo it.
- Rendering problems that come from the importer or `_sass/notion.scss` are fixed there, so
  later posts benefit too.

## 3. Publish — "push 해줘"

Only on an explicit request in the current conversation. Approval of one post does not cover the next.

### Mandatory flag gate

Before every import or publication, read the mandatory CTF flag redaction rules
in `AGENTS.md` and `docs/flag-redaction.md`. Use the project-local OCR Python
environment to run the importer. It sanitizes text and image bytes in staging;
missing dependencies or failed attachment downloads block the import.

For existing or manually edited posts, run
`tools/notion-post-python tools/flag_redaction.py --apply`.
The wrapper keeps Python, pinned OCR dependencies and caches inside `.cache/`.
Visually inspect all flag-result screenshots, then run
`python3 tools/flag_redaction.py --check`. After the production build, run
`python3 tools/flag_redaction.py --check --site _site`. Both MUST pass before
commit/push. Stage the sanitized assets and image manifest with the posts.
Never bypass masking, use a CSS-only mask, commit an original backup, or approve
an unreadable/nonstandard flag image just to pass the gate. Notion stays intact.
The local pre-commit hook (`core.hooksPath=.githooks`) must be active. It checks
the staged snapshot, not merely the working tree. Never bypass it with
`--no-verify`. CI independently checks source and built artifacts.

1. Run the CI checks locally (production build + htmlproofer, see `AGENTS.md`). If they fail,
   fix and report instead of pushing.
2. `git status`, then stage only what belongs to this publish:
   - the post file (and the removed old path if the import moved it),
   - its `assets/img/notion/<page-id>/` folder,
   - importer, style or docs changes made during this session, if any.

   Do not stage `_site/`, `vendor/`, `.bundle/`, `--record` dumps or unrelated files.
3. Commit with a message like `Add post: <title>` (or `Update post: <title>` for a re-import),
   push to `main`.
4. Stop the preview server, then tell the user the push is done. If `gh` is available, report the
   Pages deploy run status (`gh run list --workflow pages-deploy.yml -L 1`). The live URL is
   `https://스우스우.site/posts/<slug>/`.

## Safety

- The repository is public. If the page looks private (personal data, credentials, internal
  notes), point it out before pushing.
- Never push without the user's explicit request, never force-push, and never rewrite history.
