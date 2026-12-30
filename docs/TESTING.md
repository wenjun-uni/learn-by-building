# Testing the demo

The test suite only uses local services and temporary databases. Never supply a real API key or personal project data for these checks.

## API and persistence

```sh
python3 -m unittest discover -s tests -v
```

Ten tests passed on macOS with Python 3.14. They exercise generated documents and exports, stage gates, invalid input, request deduplication, approval of the latest draft, task evidence, cross-project isolation, cross-origin write rejection, persistence, missing live configuration and interruption recovery.

## Browser

```sh
python3 -m pip install playwright==1.66.1
python3 -m playwright install chromium
python3 tests/browser_test.py
```

The browser test passed locally with Playwright and Chrome. Set `CHROMIUM_PATH` to an installed Chrome or Chromium executable to use it instead of the bundled browser. The test starts a loopback server, creates a sample project, approves requirements and design drafts, saves one of four tasks with evidence, reloads, reopens the project and checks the exported Markdown. It then switches the UI to English and checks the page width at 390 pixels.

The final desktop view is saved to `browser-preview.png` in the current directory. This disposable test output is ignored by Git. The suite does not call a real model, verify clipboard access, or simulate a production deployment.
