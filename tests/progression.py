from pathlib import Path
from playwright.sync_api import sync_playwright
import json, statistics
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);q=b.new_page(viewport={'width':1280,'height':720});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.set_content((root/'snowball-offline.html').read_text());q.locator('[data-action=continue]').wait_for();q.evaluate('window.requestAnimationFrame=()=>0');q.locator('[data-action=continue]').click()
 # Dash must sustain displacement even without directional input.
 q.evaluate('start(0);keys.clear();resetJoy();ability(2);for(let i=0;i<16;i++)tick(run,.05)');assert q.evaluate('run.z < -8'); print('Dash with no held direction: PASS')
 # Objectives must identify a particular target, and crystal/target radar is actually drawn.
 q.evaluate('start(10);updateHUD();renderer.draw({...run,r:run.visualR,snap:true},.1,false)');assert q.evaluate('run.l.targetKey && run.named===0 && value(run)===0');assert q.locator('#radar').is_visible();q.screenshot(path=str(root/'media'/'mission.png'))
 q.evaluate('''()=>{let r=run;let wrong=r.list.find(o=>o.cat>=3&&o.k!==r.l.targetKey);if(!wrong)wrong=r.list.find(o=>o.k!==r.l.targetKey);collect(r,wrong);if(r.named!==0||value(r)!==0)throw Error('incorrect target counted');let right=r.list.find(o=>o.k===r.l.targetKey);collect(r,right);if(value(r)!==1)throw Error('target did not count')}'''); print('Named target logic (direct collect unit scenario): PASS')
 # Controlled settlement fixture: first new record bonus, no duplicate on replay, challenge star.
 q.evaluate('''()=>{start(0);run.score=4000;run.goalAt=25;run.special=3;finish(true)}''');assert q.evaluate('lastResult.recordBonus===14&&lastResult.stars===3');q.evaluate('start(0);run.score=4000;run.goalAt=25;run.special=0;finish(true)');assert q.evaluate('lastResult.recordBonus===0&&lastResult.stars===2&&save.stars[0]===3');print('Reward, optional challenge star, replay best stars: PASS (settlement fixture)')
 # Adaptive resolution is tested by deliberately providing slow then fast frames.
 q.evaluate('start(0);renderer.autoScale=1;renderer.frameAvg=0;renderer.scaleClock=0;for(let i=0;i<25;i++)renderer.draw({...run,quality:"auto"},.1,false)');assert q.evaluate('renderer.autoScale<1');low=q.evaluate('renderer.autoScale');q.evaluate('for(let i=0;i<200;i++)renderer.draw({...run,quality:"auto"},.016,false)');assert q.evaluate('renderer.autoScale>='+str(low));print('Adaptive resolution response: PASS (synthetic frame timing)')
 # Actual measured CPU render work, NOT real device FPS.
 metrics=q.evaluate('''()=>{let a=[];for(let id of [0,15,29]){start(id);let r=run;r.visualR=r.r=3.5;let d=[];for(let i=0;i<18;i++){let t=performance.now();renderer.draw({...r,quality:'high',snap:true},.016,false);d.push(performance.now()-t)}a.push({level:id+1,backend:renderer.gl?'WebGL2':'Canvas',median:d.sort((a,b)=>a-b)[Math.floor(d.length/2)],max:Math.max(...d)})}return a}''');print('Headless render CPU ms:',json.dumps(metrics));assert not errors,errors;b.close()
# Ad-free budget based on real automated campaign scores, counts and conservative one-star wins.
rows=json.loads((root/'tests'/'campaign-results.json').read_text());coins=0;up=[0]*6;bases=[65,85,100,90,125,110]
for row in rows:
 i=row['id']-1;bonus=35+(i//5)*12+(i%5)*5;coins+=int(row['score']/45)+int(row['count']/4)+bonus+12
 while True:
  eligible=[j for j in range(6) if up[j]<5 and round(bases[j]*1.68**up[j])<=coins]
  if not eligible:break
  j=min(eligible,key=lambda j:(up[j],round(bases[j]*1.68**up[j])));coins-=round(bases[j]*1.68**up[j]);up[j]+=1
print('Conservative ad-free economy (no daily, no record, no combo bonus, no reward upgrade):',up,'remaining coins:',coins);assert all(x>=3 for x in up)
