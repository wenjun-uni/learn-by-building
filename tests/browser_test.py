"""Optional: python -m pip install playwright; playwright install chromium."""
import sys,tempfile,threading,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import app
from playwright.sync_api import sync_playwright
with tempfile.TemporaryDirectory() as tmp:
    app.DB=Path(tmp)/'test.db';app.MODE='demo';app.init();s=app.ThreadingHTTPServer(('127.0.0.1',0),app.Handler);threading.Thread(target=s.serve_forever,daemon=True).start()
    try:
        with sync_playwright() as pw:
            opts={'headless':True};exe=os.environ.get('CHROMIUM_PATH');
            if exe:opts['executable_path']=exe
            browser=pw.chromium.launch(**opts);page=browser.new_page(viewport={'width':1440,'height':1000},accept_downloads=True);base=f'http://127.0.0.1:{s.server_port}';page.goto(base);page.get_by_role('button',name='＋ 创建你的项目').click();page.locator('#project-name').fill('AI Language Lab');page.locator('#project-idea').fill('Build a vocabulary practice app');page.get_by_role('button',name='创建项目 →').click();page.get_by_role('button',name='生成方案 ✦').click();page.get_by_role('button',name='确认此版本 →').click();page.get_by_role('button',name='生成方案 ✦').click();page.get_by_role('button',name='确认此版本 →').click();page.get_by_role('button',name='生成方案 ✦').click();page.locator('.task').first.wait_for();assert page.locator('.task').count()==4;page.locator('.task textarea').first.fill('Verified manually in browser');page.locator('.task select').first.select_option('done');page.get_by_role('button',name='保存任务').first.click();page.get_by_text('1 / 4',exact=True).wait_for();page.reload();page.get_by_role('button',name='AI Language Lab',exact=True).first.click();page.get_by_text('1 / 4',exact=True).wait_for();with_download=page.expect_download();
            with with_download as download:page.get_by_role('button',name='导出 Markdown ↗').click()
            assert 'Verified manually in browser' in Path(download.value.path()).read_text();page.get_by_role('button',name='EN / 中文').click();page.get_by_role('heading',name='Build tasks',exact=True).wait_for();page.screenshot(path='browser-preview.png',full_page=False);browser.close();print('PASS: browser creation, generation, approvals, task evidence, reload, Markdown download, language switch')
    finally:s.shutdown();s.server_close()
