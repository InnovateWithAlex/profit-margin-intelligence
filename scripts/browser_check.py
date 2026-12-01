from browser_support import *
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=launch(p)
    for w,h in [(1280,800),(1080,1350),(1080,1920),(390,844),(320,700)]:
        page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        open_app(page);ready(page,15000);page.click('#studio-toggle');page.click('#discount');ready(page,5000)
        assert page.locator('#target').inner_text()=='1,334 units required';assert page.locator('#uplift').inner_text()=='+33.4%'
        dims=page.evaluate('''()=>({w:document.documentElement.scrollWidth,h:document.documentElement.scrollHeight})''');assert dims['w']<=w,(w,dims)
        if w>=1000: assert dims['h']<=h,(w,h,dims)
        page.screenshot(path=str(ROOT/'assets'/f'alpine_{w}x{h}.png'),full_page=True)
        page.click('#apply');ready(page,15020);assert page.locator('#additional').inner_text()=='0'
        page.locator('#price').fill('60');ready(page,-25000);assert page.locator('#apply').is_disabled();assert 'unattainable' in page.locator('#target').inner_text()
        page.locator('#price').fill('-1');page.wait_for_selector('#error:not([hidden])');assert 'STALE' in page.locator('#status').inner_text();assert page.locator('#apply').is_disabled()
        page.click('#reset');ready(page,15000);page.click('#theme');assert page.locator('body').evaluate("e=>e.classList.contains('midnight')")
        if w==1280: page.screenshot(path=str(ROOT/'assets/midnight_desktop.png'))
        page.click('#studio-toggle');assert page.locator('#ledger').is_visible();assert not errors,errors
        print(f'{w}x{h}: baseline, discount, target, zero contribution, invalid, reset, theme, studio exit PASS; dimensions {dims}')
        page.close()
    browser.close()
