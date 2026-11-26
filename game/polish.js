// Original route families, feedback and camera helpers. No external assets.
export function routePoint(l,j,i,count,rand){
 const a=i/count*Math.PI*2, jitter=(rand()-.5)*1.8, lane=i%4, step=Math.floor(i/4), t=(step+.5)/Math.ceil(count/4), d=10+j*7;
 let x,z;
 switch(l.w){
 case 0: {const side=i%4, u=(t-.5)*d*1.9;[x,z]=side===0?[u,-d]:side===1?[d,u]:side===2?[-u,d]:[-d,-u];break;}
 case 1: {const ang=a+j*.38;let rr=d+Math.sin(ang*3+l.n)*2.2;x=Math.cos(ang)*rr;z=Math.sin(ang)*rr;break;}
 case 2: {const u=(t-.5)*d*1.95;[x,z]=lane===0?[-d,u]:lane===1?[d,u]:lane===2?[u,-d*.78]:[u,d*.78];break;}
 case 3: {const b=(step%2?1:-1)*(d*.65+(step%3)*2.1);const u=(t-.5)*d*2.15;[x,z]=lane===0?[u,-d]:lane===1?[u,d]:lane===2?[b,u]:[-b,u];break;}
 case 4: {const u=(t-.5)*d*2.1;[x,z]=lane===0?[u,-d]:lane===1?[-u,d]:lane===2?[-d*.8,u]:[d*.8,-u];x+=Math.sin(z*.12+l.n)*1.6;break;}
 default:{const ang=a+j*.35;let rr=d*(.88+.22*Math.abs(Math.cos(ang*2)));x=Math.cos(ang)*rr;z=Math.sin(ang)*rr;break;}
 }
 const rot=(l.n-2)*.13, cs=Math.cos(rot),sn=Math.sin(rot);return [x*cs-z*sn+jitter,z*cs+x*sn-jitter*.55];
}
export function abilityIcon(i){const paths=['<path d="M3 15 8 5l4 6 3-4 6 8M2 19c4-2 6 2 10 0s7-1 10-1"/>','<path d="M5 4v9a7 7 0 0 0 14 0V4h-5v9a2 2 0 0 1-4 0V4zM5 9h5m4 0h5"/>','<path d="m14 2-9 12h7l-2 8 9-12h-7zM2 6h5M1 18h5"/>','<path d="M20 6c-5-5-16-2-16 4s12 7 14 2-5-6-7-3 2 4 3 2M5 18c5 4 13 2 16-2"/>'];return `<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${paths[i]}</svg>`}
export function bigImpact(r,o,settings){
 if(o.cat<2)return;
 const low=settings.quality==='low'||settings.effects===false, count=low?5:10+o.cat*5;
 r.waves??=[];r.waves.push({x:o.x,z:o.z,r:o.r,life:1,max:1,color:o.cat>=4?'#ffd48a':'#e8fbff'});if(r.waves.length>12)r.waves.shift();
 for(let i=0;i<count&&r.particles.length<300;i++){let a=i*2.399, v=(2+o.cat*.65)*(0.55+Math.random());r.particles.push({x:o.x+Math.cos(a)*o.r*.38,z:o.z+Math.sin(a)*o.r*.38,y:.5+Math.random()*o.r*1.3,vx:Math.cos(a)*v,vz:Math.sin(a)*v,vy:2.5+Math.random()*o.cat,s:.12+Math.random()*.11*o.cat,color:i%4===0?'#effaff':o.color,life:.75+Math.random()*.6,a,kind:i%5===0?'sphere':'box'})}
 if(o.cat>=3){r.impactTime=r.elapsed;r.impactCat=o.cat;}
}
export function cameraClearance(state,eye,target){
 // Lift line of sight over nearby solid buildings, with a smooth distance falloff.
 let lift=0,dx=eye[0]-target[0],dz=eye[2]-target[2],d2=dx*dx+dz*dz||1;
 for(const o of state.list||[]){if(!o.alive||o.cat<3)continue;let t=((o.x-target[0])*dx+(o.z-target[2])*dz)/d2;if(t<.13||t>.88)continue;let gap=Math.hypot(o.x-target[0]-dx*t,o.z-target[2]-dz*t);if(gap>o.r*1.15)continue;let height=o.r*(o.k==='tower'?3.4:o.k==='house'?2:1.3);lift=Math.max(lift,Math.min(11,Math.max(0,(height+1.5-eye[1]*t)/t))*(1-gap/(o.r*1.15)));}return lift;
}
// Ground design follows route families and is kept flat to avoid fake collisions.
export function groundDetails(renderer,state,world,bound){
 const add=(...v)=>renderer.add(...v), b=(x,z,sx,sz,c,a=0)=>add('box',x,.008,z,sx,.009,sz,c,a,0,-1), disk=(x,z,sx,sz,c)=>add('cylinder',x,.012,z,sx,.01,sz,c,0,0,-1);
 const r=state.r||1, x=state.x,z=state.z, near=(a,b)=>Math.hypot(a-x,b-z)<Math.max(30,18+r*8), n=state.l?.n||0;
 const palette=['#edf8fc','#e2f2f7','#edf5fa','#e7f2f8','#e4eff4','#e4eff9'];
 for(let i=-bound+4;i<bound;i+=9)for(let j=-bound+4;j<bound;j+=9){let t=Math.sin(i*2.17+j*3.19+n*6.5),u=i+t*2,v=j+Math.cos(i*1.37+j)*2;if(near(u,v))disk(u,v,1.4+Math.abs(t)*2.1,1.1+Math.abs(t)*1.6,palette[world]);}
 if(world===0){for(let a of[-20,20]){b(a,0,5,13,'#dcecf3');for(let j=-5;j<=5;j+=2)b(a,j,4.1,.045,'#b7d7e5');}}
 if(world===1){for(let j=0;j<4;j++){let a=j*Math.PI/2+n*.12;disk(Math.cos(a)*17,Math.sin(a)*17,6.4,4.2,'#e0f0f3');}}
 if(world>=2){let step=world===5?20:world===4?16:14;for(let i=-bound+step/2;i<bound;i+=step)for(let j=-bound+step/2;j<bound;j+=step){if(!near(i,j))continue;for(let k=-2;k<=2;k++)b(i+k*.65,j+2.6,.38,1.1,'#f6fbfd');if(world===4){for(let k=0;k<3;k++)b(i+4,j-4+k*1.3,2.4,.10,'#e1ba79');}else if(world===5)disk(i+step*.5,j+step*.5,3,3,'#d7e6ef');}}
}
