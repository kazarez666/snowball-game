from playwright.sync_api import sync_playwright
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);
 for w,h,mobile in [(1280,720,False),(720,1280,True)]:
  q=b.new_page(viewport={'width':w,'height':h},has_touch=mobile,is_mobile=mobile);q.set_content((root/'snowball-offline.html').read_text());q.locator('[data-action=continue]').wait_for();q.evaluate('window.requestAnimationFrame=()=>0');
  for idx,level in enumerate([1,24]):
   q.evaluate('id=>{start(id);for(let i=0;i<(id===24?650:170);i++){let r=run,o=r.list.filter(o=>o.alive&&r.r>=o.r*(.82+o.res*.12)).sort((a,b)=>Math.hypot(a.x-r.x,a.z-r.z)-Math.hypot(b.x-r.x,b.z-r.z))[0];if(o){let x=o.x-r.x,z=o.z-r.z,d=Math.hypot(x,z)||1;joy.x=x/d;joy.z=z/d}tick(r,.05)}updateHUD();renderer.draw({...run,r:run.visualR,snap:true},.1,false)}',level);q.wait_for_timeout(150);path=root/'media'/f'{"mobile" if mobile else "desktop"}-{idx+1}.png';q.screenshot(path=str(path));Image.open(path).convert('RGB').save(path)
  q.close()
 b.close()
