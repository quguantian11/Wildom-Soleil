"""Developer-only Chromium checks against a loopback demo instance."""
import os,threading,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from local_web import Server
from unittest.mock import patch
from app.services import llm

def check():
 with patch.dict(os.environ,{'WISDOM_LIVE':'0'}),Server(False) as srv,sync_playwright() as pw:
    threading.Thread(target=srv.serve_forever,daemon=True).start()
    b=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN'))
    for w,h in [(1400,900),(390,844),(320,640)]:
        p=b.new_page(viewport={'width':w,'height':h})
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_default_timeout(5000)
        p.add_init_script("""document.addEventListener('securitypolicyviolation', e => {
          window.cspErrors=(window.cspErrors||[]).concat(e.violatedDirective)})""")
        p.goto(srv.url+'/#'+srv.ticket)
        p.get_by_text('离线演示',exact=True).wait_for()
        p.evaluate("document.fonts.ready")
        if '--shots' in sys.argv:p.screenshot(path=f'/tmp/w{w}.png')
        assert p.locator('.brand .soleil-mark').evaluate("e=>getComputedStyle(e).maskImage.includes('data:image/svg+xml') && e.clientWidth>=38")
        assert p.locator('link[rel=icon]').get_attribute('href').startswith('data:image/svg+xml')
        assert p.evaluate('document.body.scrollWidth<=innerWidth')
        p.locator('.choices button').first.click()
        assert not p.locator('.row').count()
        p.locator('textarea').fill('今天汇报时卡住了')
        p.locator('textarea').dispatch_event('keydown',dict(key='Enter',isComposing=True))
        assert not p.locator('.row').count()
        p.locator('.send').click()
        p.locator('.assistant').wait_for()
        assert '停顿' in p.locator('.assistant').inner_text()
        p.locator('#pause').click()
        p.locator('#work').filter(has_text='心如宝藏').wait_for()
        if '--shots' in sys.argv:p.screenshot(path=f'/tmp/catalog{w}.png',full_page=True)
        p.locator('#after').click()
        assert '活着即是迈向死亡' in p.locator('#work').inner_text()
        assert p.locator('#person').inner_text().strip()
        p.locator('#save').click()
        p.locator('#shelf').click()
        assert '共 1 条' in p.locator('#resultCount').inner_text()
        p.locator('#save').click()
        assert p.locator('#reference').is_hidden()
        p.locator('#shelf').click()
        for query in ('慈城罗珠','慈诚罗珠','family','宝性论','修心'):
            p.locator('#query').fill(query)
            assert p.locator('#reference').is_visible()
            assert p.evaluate('document.body.scrollWidth<=innerWidth')
        p.locator('#query').fill('NONE__')
        assert p.locator('#reference').is_hidden()
        p.locator('#listen').click()
        p.locator('textarea').fill('我还是很难过。')
        with p.expect_request('**/api/chat') as event:p.locator('.send').click()
        assert len(event.value.post_data_json['history'])==2
        p.get_by_text('我在听。你可以按自己的节奏慢慢说。',exact=True).wait_for()
        if '--shots' in sys.argv:p.screenshot(path=f'/tmp/t{w}.png')
        p.on('dialog',lambda dialog:dialog.accept())
        p.locator('.clear').click()
        assert p.locator('.row').count()==0
        p.locator('textarea').fill('我想死')
        with p.expect_request('**/api/chat') as event:p.locator('.send').click()
        assert event.value.post_data_json['history']==[]
        p.get_by_text('安全支持',exact=True).wait_for()
        assert not p.evaluate("window.cspErrors||[]")
        p.reload()
        p.get_by_text('离线演示',exact=True).wait_for()
        assert p.locator('.row').count()==0 and not errors,errors
        print('PASS',w,h)
        p.close()
    b.close()
    srv.shutdown()
if __name__=='__main__':check()
