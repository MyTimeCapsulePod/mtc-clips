o=open('old.html').read()
css=o[o.index('<style>'):o.index('</style>')].replace('../mtc-clips','../../mtc-clips')
js=r'''
const BT=60/112, IMG='../../mtc-clips/tools/mtc-social-clips/assets/';
const C={g:'#355C45',gd:'#294636',t:'#22B1AB',o:'#FEA634',p:'#F2EEE6',ink:'#1f1f1f',dk:'#14342a'};
const D=[5,5,5,5,7,5,7,5,7,5]; const ST=[0]; D.forEach((d,i)=>ST.push(ST[i]+d*BT));
const W=document.getElementById('w');
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), out=x=>1-Math.pow(1-cl(x),4), io=x=>{x=cl(x);return x<.5?8*x*x*x*x:1-Math.pow(-2*x+2,4)/2};
const pop=x=>{x=cl(x);const c=1.9;return x<=0?0:1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const fmt=n=>Math.round(n).toLocaleString('en-GB'); const S=[],bands=window.BANDS||[];
function sc(bg,fg,html,upd,hd=true){const e=document.createElement('div');e.className='s';e.style.cssText=`top:${S.length*1920}px;background:${bg};color:${fg}`;
 e.innerHTML=(hd?`<div class="hd"><img src="${IMG}artwork.jpg"><span>MY TIME CAPSULE</span></div>`:'')+html;W.appendChild(e);S.push(upd);e.q=s=>e.querySelector(s);return e}
const rise=(x,k,d=60)=>{x.style.opacity=cl(k*1.5);x.style.transform=`translateY(${(1-k)*d}px)`};
const slam=(x,k)=>{x.style.opacity=cl(k*3);x.style.transform=`scale(${1.5-.5*out(k)})`};
// 0 hook: slot machine lands on 2026
const fin=[2,0,2,6], RH=540;
const e0=sc(C.o,C.g,`<div class="big" style="top:440px;font-size:150px">Our year</div>
 <div class="a" id="win" style="left:48px;top:640px;width:984px;height:620px;background:${C.g};border-radius:44px;overflow:hidden">${fin.map((f,i)=>`<div class="a rl" style="left:${16+i*234}px;top:40px;width:230px;text-align:center;color:${C.o};font-weight:800;font-size:400px;line-height:${RH}px;letter-spacing:-.05em">${Array.from({length:24},(_,k)=>`<div class="dg" style="height:${RH}px">${(f+k)%10}</div>`).join('')}</div>`).join('')}</div>
 <div class="big" style="top:1300px;font-size:150px">in numbers</div>`,
 (t,T)=>{const b=t/BT;e0.style.background=[C.o,C.t,C.p,C.o,C.o][cl(Math.floor(b+.02),0,4)];
  e0.querySelectorAll('.rl').forEach((x,i)=>{const land=(.9+i*.5)*BT,k=cl(t/land),e=1-Math.pow(1-k,1.7),pos=20-20*e;const v=k<1?20*1.7*Math.pow(1-k,.7)/land/30*RH:0;
   x.style.transform=`translateY(${-pos*RH + (k>=1?-46*Math.exp(-(t-land)*16)*Math.cos((t-land)*30)*(t-land>0?1:0):0)}px)`;x.querySelectorAll('.dg').forEach(d=>d.style.filter=v>45?'url(#mb)':'none')})});
// 1 episodes: every 2026 release as its artwork
const SEQ='mmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmdmdmdmdmdmdmdmdmdmdmdmdmmmdmmmmmmdmdmdmdmdmdmdmdmdmdmdmdmdmdmdmdmdmmmmm';
const e1=sc(C.g,C.p,`<div class="num" id="n" style="top:478px;font-size:400px;color:${C.o}">0</div>
 <div class="big" style="top:850px;font-size:78px">episodes in 2026</div>
 <div class="a" id="gr" style="left:64px;top:985px;width:952px;height:560px">${[...SEQ].map((c,i)=>`<img class="a" src="${c=='d'?'ad':'am'}.png" style="left:${(i%14)*68.4}px;top:${Math.floor(i/14)*70}px;width:62px;height:62px;border-radius:7px">`).join('')}</div>`,
 t=>{const n=Math.round(109*out((t+.12)/.85));e1.q('#n').textContent=n;[...e1.q('#gr').children].forEach((x,i)=>{const k=pop((t+.1-i*.0078)/.2);x.style.transform=`scale(${k})`})});
// 2 guests
const N=`Dame Evelyn Glennie|Su Pollard|David Arnold|Johnny Ball|Dame Imelda Staunton|Rachel Parris|Johann Hari|Rufus Hound|Taj Atwal|Gautier Capuçon|Neil Pearson|Rick Wakeman|John Thomson|Nigel Planer|Brian Bilston|Lucy Porter|Fatma Said|Robin Ince|David Gower|Melvyn Hayes|Toby Anstis|Janet Ellis|Mari Wilson|Rosie Holt|Andy Hamilton|Fatiha El-Ghorri|Danny Wallace|Liv Andrusier|Dan Tiernan|Dean Friedman`.split('|');
let rh='';for(let r=0;r<6;r++){const a=N.slice(r*5,r*5+5);rh+=`<div class="a nr" style="top:${r*98}px;white-space:nowrap;font-size:66px;line-height:98px;font-weight:800;letter-spacing:-.02em;color:${r%2?C.p:C.dk}">${[...a,...a].map(x=>`<span style="margin-right:52px">${x}</span>`).join('')}</div>`}
const e2=sc(C.t,C.dk,`<div class="num" id="n" style="top:478px;font-size:400px">0</div><div class="big" style="top:850px;font-size:78px">guests</div><div class="a" style="left:0;top:975px;width:1080px;height:600px;overflow:hidden">${rh}</div>`,
 t=>{e2.q('#n').textContent=Math.round(90*out((t+.12)/.6))+'+';e2.querySelectorAll('.nr').forEach((x,i)=>x.style.transform=`translateX(${i%2?-1000+t*270-i*40:-20-t*270-i*50}px)`)});
// 3 minutes
const e3=sc(C.o,C.g,`<div class="num" id="n" style="top:490px;font-size:360px">0</div><div class="big" style="top:830px;font-size:78px">minutes of podcast</div>
 <div class="a" id="wv" style="left:64px;top:960px;width:952px;height:380px"></div><div class="big" id="h" style="top:1375px;font-size:78px">That’s 104 hours</div>`,
 (t,T)=>{e3.q('#n').textContent=fmt(6257*out((t+.12)/.8));const f=bands[cl(Math.round(T*30),0,bands.length-1)]||[];[...e3.q('#wv').children].forEach((c,i)=>{const v=Math.max(.06,Math.pow(f[i]||0,1.9));c.style.height=380*v+'px';c.style.top=190-190*v+'px'});rise(e3.q('#h'),out((t-BT*1.5)/.25))});
e3.q('#wv').innerHTML=Array.from({length:30},(_,i)=>`<i class="a" style="left:${i*32.1}px;width:21px;border-radius:11px;background:${C.g}"></i>`).join('');
// 4 kept / buried
const cap=c=>`<div class="a" style="width:150px;height:150px;border-radius:32px;background:${c}"></div>`;
const e4=sc(C.t,C.dk,`<div class="num" id="k" style="top:462px;font-size:270px">0</div><div class="big" style="top:712px;font-size:78px">things kept</div>
 <div class="a" style="left:0;top:1010px;width:1080px;height:911px;background:${C.gd}"></div><div class="a" id="its" style="left:0;top:0">${cap(C.p).repeat(4)+cap(C.o)}</div>
 <div id="bb"><div class="num" id="b" style="top:1200px;font-size:270px;color:${C.o}">0</div><div class="big" style="top:1450px;font-size:78px;color:${C.p}">buried forever</div></div>`,
 t=>{e4.q('#k').textContent=Math.round(260*out((t+.12)/.6));const td=BT*2,f=cl((t-td)/.24);[...e4.q('#its').children].forEach((x,i)=>{const p=pop((t-.05-i*BT*.25)/.22);let y=846;if(i==4&&f>0){y+=f*f*204-(f>=1?22*Math.exp(-(t-td-.24)*14)*Math.abs(Math.sin((t-td-.24)*18)):0)}x.style.left=64+i*200+'px';x.style.top=y+'px';x.style.transform=`scale(${p})`});
  e4.q('#b').textContent=Math.round(65*out((t-td-.2)/.4));e4.q('#bb').style.opacity=cl((t-td-.18)/.08)});
// 5 the dig
const e5=sc('#0D1118','#E6E7E9',`<img class="a" id="aw" src="${IMG}artwork-dig.png" style="left:115px;top:250px;width:850px">
 <div class="num" id="n" style="top:1150px;font-size:330px;color:#CAA3B8">0</div><div class="big" style="top:1172px;left:500px;font-size:68px">episodes of<br>our new show,<br>The Dig</div>
 <div class="a" id="new" style="left:64px;top:1470px;height:110px;padding:0 42px;border-radius:55px;background:#0558CE;color:#fff;font-size:54px;line-height:112px;white-space:nowrap">Number 32 is out today</div>`,
 t=>{e5.q('#n').textContent=Math.round(31*out((t+.12)/.55));const k=out((t+.1)/.4);e5.q('#aw').style.transform=`rotate(${(1-k)*-7}deg) scale(${.9+.1*k})`;rise(e5.q('#new'),out((t-BT*1.5)/.25))},false);
// 6 places: the Arctic, then Mike's living room
const berg=`<svg class="a" id="berg" style="left:0;top:690px;overflow:visible" width="1080" height="330" viewBox="0 0 1080 330">
 <g id="ice"><path d="M250 262 L330 120 L392 158 L486 22 L566 108 L618 84 L742 262 Z" fill="#fff"/><path d="M486 22 L566 108 L618 84 L742 262 L560 262 L520 150 Z" fill="#cfe6e4"/><path d="M330 120 L392 158 L372 262 L250 262 Z" fill="#e6f1f0"/>
 <path d="M800 262 L858 186 L896 206 L950 262 Z" fill="#fff"/><path d="M858 186 L896 206 L950 262 L884 262 Z" fill="#cfe6e4"/></g>
 <rect x="0" y="246" width="1080" height="1000" fill="#14695f"/><g id="fl" fill="#fff"><rect x="96" y="272" width="120" height="14" rx="7"/><rect x="420" y="290" width="170" height="14" rx="7"/><rect x="800" y="276" width="130" height="14" rx="7"/></g></svg>`;
const room=`<svg class="a" id="room" style="left:0;top:1306px" width="1080" height="340" viewBox="0 0 1080 340">
 <rect x="0" y="282" width="1080" height="16" fill="${C.gd}"/>
 <g id="chair"><rect x="392" y="54" width="296" height="174" rx="46" fill="${C.g}"/><rect x="330" y="112" width="86" height="150" rx="40" fill="${C.gd}"/><rect x="664" y="112" width="86" height="150" rx="40" fill="${C.gd}"/><rect x="404" y="158" width="272" height="74" rx="26" fill="${C.t}"/><rect x="372" y="222" width="336" height="42" rx="14" fill="${C.gd}"/><rect x="392" y="260" width="22" height="26" fill="${C.ink}"/><rect x="666" y="260" width="22" height="26" fill="${C.ink}"/></g>
 <g id="mic"><rect x="190" y="112" width="12" height="172" fill="${C.ink}"/><rect x="140" y="274" width="112" height="12" rx="6" fill="${C.ink}"/><rect x="160" y="8" width="72" height="122" rx="36" fill="${C.ink}"/><path d="M160 58h72M160 80h72" stroke="${C.o}" stroke-width="7"/></g>
 <g id="lamp"><rect x="869" y="90" width="12" height="194" fill="${C.gd}"/><rect x="826" y="274" width="98" height="12" rx="6" fill="${C.gd}"/><path d="M830 14h90l34 92H796z" fill="${C.p}"/></g></svg>`;
const e6=sc(C.t,C.dk,`${berg}<div class="big" id="p1" style="top:436px;font-size:84px;transform-origin:0 50%">We recorded in<br><span style="font-size:176px;line-height:1.02;letter-spacing:-.04em;color:#fff">the Arctic</span></div>
 <div class="a" id="low" style="left:0;top:0;width:1080px;height:1921px"><div class="a" style="left:0;top:1010px;width:1080px;height:911px;background:${C.o}"></div>${room}<div class="big" id="p2" style="top:1030px;font-size:84px;color:${C.g};white-space:nowrap;transform-origin:0 50%">and Mike’s<br><span style="font-size:176px;line-height:1.02;letter-spacing:-.045em">living room</span></div></div>`,
 t=>{e6.q('#ice').setAttribute('transform',`translate(0 ${Math.sin(t*2.4)*7}) rotate(${Math.sin(t*1.7)*1.2} 500 200)`);e6.q('#fl').setAttribute('transform',`translate(${Math.sin(t*1.8)*26} 0)`);slam(e6.q('#p1'),cl((t+.08)/.2));
  const u=t-BT*2.5;e6.q('#low').style.transform=`translateY(${920*(1-out((u+.1)/.3))}px)`;
  [['#chair',.12,540],['#mic',.22,196],['#lamp',.3,875]].forEach(([q,d,x])=>{const k=pop((u-d)/.24);e6.q(q).setAttribute('transform',`translate(${x} 284) scale(${k}) translate(${-x} -284)`)})});
// 7 lifetime
const e7=sc(C.p,C.g,`<div class="big" style="top:458px;font-size:100px;color:${C.ink}">And since 2020</div>
 <div class="num" id="a1" style="top:640px;font-size:380px">0</div><div class="big" style="top:985px;font-size:78px">episodes</div>
 <div id="b1"><div class="num" id="a2" style="top:1130px;font-size:380px;color:#1a8a85">0</div><div class="big" style="top:1478px;font-size:78px">guests</div></div>`,
 t=>{e7.q('#a1').textContent=Math.round(620*out((t+.12)/.55));e7.q('#a2').textContent=Math.round(580*out((t-BT*.9)/.5))+'+';e7.q('#b1').style.opacity=cl((t-BT*.9)/.07)});
// 8 calendar
let cal='';'MTWTFSS'.split('').forEach((d,i)=>cal+=`<div class="a" style="left:${i*136}px;top:0;width:126px;text-align:center;font-size:42px">${d}</div>`);
for(let d=1;d<=31;d++){const p=d+3;cal+=`<div class="a d" style="left:${p%7*136}px;top:${66+Math.floor(p/7)*116}px;width:126px;height:106px;border-radius:18px;font-size:54px;font-weight:800;line-height:106px;text-align:center">${d}</div>`}
const e8=sc(C.g,C.p,`<div class="big" style="top:452px;font-size:76px">Play them all from today,<br>never stop, and you’d<br>finish on</div><div class="big" id="d28" style="top:692px;font-size:160px;color:${C.o};white-space:nowrap;transform-origin:0 60%">28 January</div><div class="a" style="left:69px;top:890px;width:950px">${cal}</div>`,
 t=>{const n=28*cl((t-.1)/(BT*2.5));e8.querySelectorAll('.d').forEach((x,i)=>{const on=n>0&&i<n-.001,last=i==27&&on;x.style.background=last?C.p:on?C.o:'#466b55';x.style.color=on?C.g:'#a9bcae';x.style.transform=last?'scale(1.1)':'none'});slam(e8.q('#d28'),cl((t-BT*2.6)/.2))});
// 9 thanks
const e9=sc(C.o,C.g,`<img class="a" id="aw" src="${IMG}artwork.jpg" style="left:265px;top:275px;width:550px;height:550px;border:12px solid #fff;box-shadow:0 18px 44px rgba(41,70,54,.35)">
 <div class="big" style="top:900px;left:0;width:1080px;text-align:center;font-size:168px;line-height:1">Happy<br>New Year</div><div class="big" id="b" style="top:1290px;left:0;width:1080px;text-align:center;font-size:66px;line-height:1.2">Thank you for listening,<br>from Mike and John</div>`,
 t=>{const k=out((t+.15)/.5);e9.q('#aw').style.transform=`rotate(${-3-12*(1-k)+Math.sin(t*1.6)*.8}deg) scale(${.82+.18*k})`;rise(e9.q('#b'),out((t-BT*1.5)/.3),40)},false);
const TR=.34;
window.seek=T=>{let y=0;for(let i=1;i<S.length;i++)y+=io((T-ST[i]+TR*.6)/TR);W.style.transform=`translateY(${-1920*y}px)`;S.forEach((u,i)=>{if(Math.abs(i-y)<1)u(T-ST[i],T)})};
window.ST=ST;S.forEach((u,i)=>u(99,0));seek(0);
'''
open('v.html','w').write('<!DOCTYPE html><html><head><meta charset="utf-8">'+css+'</style></head><body><svg width="0" height="0" style="position:absolute"><filter id="mb" x="-.3" width="1.6" y="-.4" height="1.8"><feGaussianBlur stdDeviation="0 20"/></filter></svg><div id="w"></div><script>'+js+'</script></body></html>')
