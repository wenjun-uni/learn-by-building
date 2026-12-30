# Learn by Building

![Learn by Building](showcase/cover.svg)

[简体中文](README.md) · [Architecture & roadmap · 中文](DEVELOPMENT.md) · [Checks](https://github.com/wenjun-uni/learn-by-building/actions/workflows/checks.yml) · [Releases](https://github.com/wenjun-uni/learn-by-building/releases)

Turn a project idea into requirements, a design and executable tasks. Review each draft, capture evidence of the work you did and export a Markdown report. The default demo uses local templates.

![Learn by Building · Sample session](showcase/preview.png)

## Start offline

Use Python 3.10 or later. No third-party packages are needed to run the app.

- macOS or Linux — `python3 app.py`
- Windows — `py app.py`

Open the [workspace](http://127.0.0.1:8000/). If that port is occupied, add `--port 8001` and use the new address. Stop with Ctrl+C.

## Walk through a project

Create a fictional vocabulary app. Generate requirements, review and approve them, then repeat for the design. Generate tasks and copy a task instruction into your own development tool. Record evidence from the actual work before changing the task status. Export Markdown and inspect the result.

Approved requirements and designs are locked. Start a new project to revise them. The app does not run Codex or independently verify task completion.

## Optional live mode

Set `LBB_MODE` to `live`, `LBB_API_URL` to a full HTTPS Chat Completions endpoint and `LBB_MODEL` to a compatible model ID. Supply `LBB_API_KEY` through the process environment. See the [shell examples](README.md) for hidden input. The provider receives project text and approved documents and may charge for calls. Avoid sensitive content. Check provider status and billing before retrying timeouts.

## Storage and testing

This is a single-user loopback service without authentication. Use a single process per database. Stop the app before backing up the whole `data/` directory. Keep it private.

Run `python3 -m unittest discover -s tests -v`. The optional `tests/browser_test.py` requires Playwright and Chromium. See the [test notes](docs/TESTING.md).

## Related projects

[AXIOM](https://github.com/wenjun-uni/axiom-local) · [BuildLens](https://github.com/wenjun-uni/buildlens-research) · [All projects](https://github.com/wenjun-uni/wenjun-uni)

## License

[MIT](LICENSE) applies to the original code contributed here. Upstream code, third-party data, assets and trademarks retain their own terms.
