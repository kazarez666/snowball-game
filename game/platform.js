export class Platform{
 constructor(){this.sdk=null;this.player=null;this.active=false;this.busy=false;this.lastAd=Date.now();this.readyCalled=false;this.local=['localhost','127.0.0.1',''].includes(location.hostname)}
 async init(){if(this.local)return;try{if(!window.YaGames)await new Promise((resolve,reject)=>{const s=document.createElement('script');s.src='/sdk.js';s.async=true;s.onload=resolve;s.onerror=reject;document.head.append(s);setTimeout(reject,3500)});this.sdk=await Promise.race([window.YaGames.init(),new Promise((_,r)=>setTimeout(r,3500))]);}catch{} }
 get lang(){return this.sdk?.environment?.i18n?.lang==='en'?'en':'ru'}
 ready(){if(!this.readyCalled){this.readyCalled=true;try{this.sdk?.features?.LoadingAPI?.ready()}catch{}}}
 gameplay(on){if(on===this.active)return;this.active=on;try{this.sdk?.features?.GameplayAPI?.[on?'start':'stop']()}catch{}}
 async cloud(){try{this.player=await this.sdk?.getPlayer();return (await this.player?.getData(['snowball']))?.snowball}catch{return null}}
 save(data){if(!this.player)return;this.pending=JSON.parse(JSON.stringify(data));if(this.saveTimer)return;this.saveTimer=setTimeout(()=>{this.saveTimer=null;try{this.player?.setData({snowball:this.pending},true)?.catch(()=>{})}catch{}},1200)}
 ad(rewarded,onReward,onState){if(this.busy||!this.sdk?.adv)return Promise.resolve(false);this.busy=true;onState(true);return new Promise(resolve=>{let given=false,done=false;const finish=(ok=false)=>{if(done)return;done=true;this.busy=false;onState(false);resolve(ok)};const callbacks={onOpen:()=>{},onRewarded:()=>{if(!done&&!given){given=true;onReward?.()}},onClose:()=>finish(given),onError:()=>finish(false)};try{this.sdk.adv[rewarded?'showRewardedVideo':'showFullscreenAdv']({callbacks})}catch{finish(false)}})}
}
