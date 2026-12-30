# Test evidence
Executed: `python -m unittest discover -s tests -v` — 10 tests passed in 5.235s: full workflow/export, out-of-order stage gates, invalid inputs, repeated request ID, latest draft approval, evidence and cross-project task isolation, cross-origin write rejection, persistence, missing live configuration failure, interrupted request recovery.
Executed: Python compile and Node syntax check — passed.
Attempted: `CHROMIUM_PATH=/usr/bin/chromium python tests/browser_test.py` — browser started, navigation to loopback was blocked with ERR_BLOCKED_BY_ADMINISTRATOR. UI flow, responsive rendering, clipboard and download behavior not verified in a real browser. Browser test included, but must run locally; not counted as pass. No real model API call executed. No independent reviewer-agent swarm performed.

Manual acceptance: create a project, try empty name/idea, generate requirements, regenerate and approve latest, generate and approve design, generate tasks, attempt Done without evidence, save evidence, refresh and reopen project, export Markdown, switch language, restart server and verify data. Confirm demo banner; if testing live, inspect provider costs and error handling.

Known limitations: no public auth, no edit/reopen of approved plans, no task deletion, no automatic code execution, no actual AI feedback in demo mode, no proof of provider exactly-once billing, task progress self-reported. Single server instance only. UI refresh resets active view to home. No production security audit.
