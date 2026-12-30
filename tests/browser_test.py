"""Demo-only workflow. Install Playwright and its Chromium browser first."""
import os
from pathlib import Path
import sys
import tempfile
import threading

from playwright.sync_api import expect, sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import app


def exercise(page, url):
    def press(label):
        page.get_by_role('button', name=label, exact=True).click()

    page.goto(url)
    press('＋ 创建你的项目')
    page.locator('#project-name').fill('AI Language Lab')
    page.locator('#project-idea').fill('Build a vocabulary practice app')
    page.locator('#content-language').select_option('en')
    press('创建项目 →')
    for _ in range(2):
        press('生成方案 ✦')
        press('确认此版本 →')
    press('生成方案 ✦')
    tasks = page.locator('.task')
    expect(tasks).to_have_count(4)
    task = tasks.first
    evidence = 'Verified manually in browser'
    task.locator('textarea').fill(evidence)
    task.locator('select').select_option('done')
    task.get_by_role('button', name='保存任务').click()
    progress = page.get_by_text('1 / 4', exact=True)
    expect(progress).to_be_visible()

    page.reload()
    page.locator('#projects').get_by_role('button', name='AI Language Lab', exact=True).click()
    expect(progress).to_be_visible()
    expect(task.locator('textarea')).to_have_value(evidence)
    with page.expect_download() as download:
        press('导出 Markdown ↗')
    assert evidence in Path(download.value.path()).read_text(encoding='utf-8')

    press('EN / 中文')
    # The summary and the list both have a "Build tasks" heading.
    panel = page.locator('section.panel').filter(has=page.locator('.task'))
    expect(panel.get_by_role('heading', name='Build tasks', exact=True)).to_be_visible()
    expect(task.get_by_role('button', name='Save task', exact=True)).to_be_visible()
    page.evaluate('window.scrollTo(0, 0)')
    page.screenshot(path='browser-preview.png', animations='disabled')
    page.set_viewport_size({'width': 390, 'height': 844})
    expect(progress).to_be_visible()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')


def main():
    with tempfile.TemporaryDirectory() as tmp:
        app.DB = Path(tmp) / 'test.db'
        app.MODE = 'demo'
        app.init()
        with app.ThreadingHTTPServer(('127.0.0.1', 0), app.Handler) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                with sync_playwright() as pw:
                    browser = pw.chromium.launch(
                        headless=True, executable_path=os.getenv('CHROMIUM_PATH') or None)
                    try:
                        page = browser.new_page(
                            viewport={'width': 1440, 'height': 1000}, accept_downloads=True)
                        exercise(page, f'http://127.0.0.1:{server.server_port}')
                    finally:
                        browser.close()
            finally:
                server.shutdown()
                thread.join()
    print('Passed: project creation, approvals, evidence, reload, export, language and mobile width')


if __name__ == '__main__':
    main()
