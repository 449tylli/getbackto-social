// Décor et personnages du Reel 007 illustré (dessins originaux). scene(t, o) met à jour les poses ; o vient de la page.
(()=>{
const G=(id,a,b,v=1)=>`<linearGradient id="${id}" x1="0" y1="0" x2="${v?0:1}" y2="${v?1:0}"><stop stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>`;
const house=(x,y,w,h,c,bal,n)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}"/><rect x="${x}" y="${y}" width="${w}" height="7" fill="#fff" opacity=".45"/>`+Array.from({length:n},(_,i)=>{const yy=y+26+i*78;return `<rect x="${x+w/2-24}" y="${yy}" width="48" height="56" rx="4" fill="${bal}"/><rect x="${x+w/2-18}" y="${yy+7}" width="16" height="22" fill="#dff1f5"/><rect x="${x+w/2+2}" y="${yy+7}" width="16" height="22" fill="#dff1f5"/><rect x="${x+w/2-28}" y="${yy+54}" width="56" height="7" rx="3" fill="#d9c08f"/>`}).join('');
const bottle=(x,y,c)=>`<rect x="${x+7}" y="${y-60}" width="16" height="32" rx="5" fill="#26312f"/><rect x="${x}" y="${y-32}" width="30" height="32" rx="8" fill="${c}"/><rect x="${x+5}" y="${y-27}" width="5" height="20" rx="2.500" fill="#fff" opacity=".55"/>`;
const face=(id,sk,bl,br)=>`<g id="${id}f"><ellipse cx="-38" cy="24" rx="17" ry="11" fill="${bl}" opacity=".5"/><ellipse cx="38" cy="24" rx="17" ry="11" fill="${bl}" opacity=".5"/>
 <g id="${id}br" stroke="${br}" stroke-width="7" stroke-linecap="round" fill="none"><path d="M-43 -29q14 -10 27 -4"/><path d="M43 -29q-14 -10 -27 -4"/></g>
 <g id="${id}op"><ellipse cx="-28" cy="-3" rx="13" ry="15" fill="#fff"/><ellipse cx="28" cy="-3" rx="13" ry="15" fill="#fff"/><g id="${id}pu"><circle cx="-28" cy="-2" r="9.500" fill="#2b1a14"/><circle cx="28" cy="-2" r="9.500" fill="#2b1a14"/><circle cx="-24.500" cy="-6" r="3.200" fill="#fff"/><circle cx="31.500" cy="-6" r="3.200" fill="#fff"/></g><path d="M-44 -9q16 -15 32 -1M-44 -9l-7 -4M44 -9q-16 -15 -32 -1M44 -9l7 -4" stroke="#2b1a14" stroke-width="5" stroke-linecap="round" fill="none"/></g>
 <g id="${id}cl" stroke="#2b1a14" stroke-width="5.500" stroke-linecap="round" fill="none"><path d="M-42 -3q14 12 28 0M42 -3q-14 12 -28 0"/></g>
 <path d="M-2 6q-8 14 4 16" stroke="${bl}" stroke-width="5" stroke-linecap="round" fill="none"/>
 <path id="${id}sm" d="M-20 40q20 19 40 0" stroke="#8c3a34" stroke-width="6" stroke-linecap="round" fill="none"/><g id="${id}mo"><path d="M-17 38h34q-2 24 -17 24t-17 -24z" fill="#7c2b2c"/><path d="M-13 38h26l-2 7h-22z" fill="#fff"/></g></g>`;
const head=(sk,sh)=>`<path d="M-25 50h50v92q2 14 12 22q-37 30 -74 0q10 -8 12 -22z" fill="${sh}"/><ellipse cx="-74" cy="4" rx="13" ry="19" fill="${sk}"/><ellipse cx="74" cy="4" rx="13" ry="19" fill="${sk}"/><path d="M-74 -20c0 -58 32 -86 74 -86s74 28 74 86c0 66 -36 106 -74 106s-74 -40 -74 -106z" fill="${sk}"/>`;
// main simple : paume et quatre doigts repliés, tournée selon l'avant-bras
const hand=(sk,sh)=>`<path d="M-8 -19q26 -8 44 0q20 3 24 11q4 12 -8 21q-22 14 -46 9q-22 -4 -22 -20t8 -21z" fill="${sk}"/><path d="M34 -7h20M34 5h22M30 16h18" stroke="${sh}" stroke-width="3.500" stroke-linecap="round"/><path d="M8 -15q14 -17 26 -9q5 8 -13 17z" fill="${sk}"/>`;
const ELENA=`<g id="E"><g id="eB"><path d="M-150 420q-8 -190 40 -236q30 -26 78 -32h64q48 6 78 32q48 46 40 236z" fill="url(#tee)"/><path d="M-32 150q32 40 64 0l8 -8h-80z" fill="#d18f66"/>
 <path d="M-70 158l-8 92q78 26 156 0l-8 -92" fill="none" stroke="#103B38" stroke-width="20"/><path d="M-88 246q88 24 176 0l16 176h-208z" fill="url(#apr)"/><rect x="-44" y="312" width="88" height="66" rx="12" fill="#0a2c2a" opacity=".55"/><path d="M-20 318v-34M2 318v-44M20 318v-28" stroke="#E3F57A" stroke-width="7" stroke-linecap="round"/></g>
 <g id="eH"><path d="M-96 -10c-26 -130 60 -150 96 -150s122 20 96 150q6 46 -16 66l-160 0q-22 -20 -16 -66z" fill="#33201b"/><circle cx="0" cy="-172" r="50" fill="#33201b"/><path d="M-34 -194q32 -26 62 -4" stroke="#5a3a2f" stroke-width="7" stroke-linecap="round" fill="none"/><path d="M-38 -134q38 18 76 0" stroke="#E3F57A" stroke-width="17" stroke-linecap="round" fill="none"/>
 ${head('#E3A67B','#c98a61')}<path d="M-80 -4c-8 -74 24 -110 80 -110s88 36 80 110c-8 -40 -30 -66 -58 -74c-26 22 -72 30 -86 34c-8 10 -14 24 -16 40z" fill="#33201b"/><path d="M-42 -92q30 -14 62 -6" stroke="#5a3a2f" stroke-width="6" stroke-linecap="round" fill="none"/>
 <circle cx="-76" cy="38" r="13" fill="none" stroke="#e0b04c" stroke-width="5"/><circle cx="76" cy="38" r="13" fill="none" stroke="#e0b04c" stroke-width="5"/>${face('e','#E3A67B','#d4745c','#33201b')}</g></g>`;
const SARAH=`<g id="S"><g id="sH0"><path d="M-104 -10c-22 -120 50 -152 104 -152s126 32 104 152c-6 70 34 120 12 212q-116 36 -232 0c-22 -92 18 -142 12 -212z" fill="#b5592f"/></g>
 <path d="M-160 420q-10 -186 44 -232q30 -24 76 -34h80q46 10 76 34q54 46 44 232z" fill="url(#swe)"/><path d="M-46 154q46 46 92 0l-10 -12h-72z" fill="#eab596"/><path d="M-48 154q48 50 96 0" fill="none" stroke="#c6604a" stroke-width="13" stroke-linecap="round"/><path d="M-90 260v150M90 260v150" stroke="#c6604a" stroke-width="5" opacity=".5"/>
 <g id="sH">${head('#F6CDB2','#e3ad8d')}<path d="M-84 24c-16 -92 22 -142 84 -142s100 50 84 142c-2 -52 -18 -88 -46 -106c-34 32 -84 26 -104 48c-10 14 -16 34 -18 58z" fill="#b5592f"/><path d="M-50 -84q34 -24 70 -12" stroke="#d98352" stroke-width="7" stroke-linecap="round" fill="none"/>${face('s','#F6CDB2','#e58a78','#8a3f1e')}</g></g>`;
document.getElementById('scene').innerHTML=`<svg viewBox="0 0 1080 1920" width="1080" height="1920"><defs>${G('wall','#FBF9F1','#EFE9DA')}${G('sky','#9fdcf0','#e4f6fa')}${G('sea','#3ea9c6','#2b86ad')}${G('tee','#ffffff','#ece6d8')}${G('apr','#1a5450','#103B38')}${G('swe','#e98268','#d86e55')}${G('tab','#ffffff','#e9e4d8')}${G('lam','#ffffff','#dcdbe6')}${G('fr','#1a5450','#0f3633')}
<radialGradient id="gl"><stop stop-color="#c9a4ff" stop-opacity=".85"/><stop offset="1" stop-color="#c9a4ff" stop-opacity="0"/></radialGradient><radialGradient id="sun"><stop stop-color="#fff6cf" stop-opacity=".9"/><stop offset="1" stop-color="#fff6cf" stop-opacity="0"/></radialGradient><clipPath id="wc"><path d="M666 610v-270a175 175 0 0 1 350 0v270z"/></clipPath></defs>
<g id="cam"><rect x="-300" y="-300" width="1700" height="2600" fill="url(#wall)"/><path d="M-300 905h1700" stroke="#ded6c2" stroke-width="8"/><rect x="-300" y="909" width="1700" height="400" fill="#E3EBE4"/>${[-150,30,210,390,570,750,930,1110].map(x=>`<rect x="${x}" y="945" width="150" height="260" rx="8" fill="none" stroke="#cddacf" stroke-width="6"/>`).join('')}
<g clip-path="url(#wc)"><rect x="660" y="150" width="360" height="470" fill="url(#sky)"/><g id="cld" fill="#fff" opacity=".9"><ellipse cx="760" cy="262" rx="52" ry="17"/><ellipse cx="790" cy="250" rx="34" ry="20"/></g><rect x="660" y="430" width="360" height="190" fill="url(#sea)"/><g id="boat"><path d="M0 0h74q-8 20 -20 20h-38q-12 0 -16 -20z" fill="#2563a8"/><path d="M-2 0h78l-2 6h-74z" fill="#f4c53d"/><path d="M4 9h62l-3 5h-56z" fill="#d8453b"/></g>
${house(664,360,92,260,'#e9cf9c','#2f7d5b',3)}${house(756,420,78,200,'#f0dcb2','#b8433a',2)}${house(938,380,90,240,'#ecd4a4','#2d6aa3',3)}<path d="M664 360q46 -52 92 0z" fill="#d9a07c"/></g>
<path d="M666 610v-270a175 175 0 0 1 350 0v270zM841 165v445M666 400h350" fill="none" stroke="#fff" stroke-width="17"/><rect x="640" y="604" width="402" height="26" rx="8" fill="#fff"/><circle cx="841" cy="380" r="420" fill="url(#sun)" opacity=".45"/>
<g><rect x="428" y="640" width="196" height="15" rx="7" fill="#c49a6c"/>${bottle(440,640,'#e4574c')}${bottle(478,640,'#f3a6b7')}${bottle(516,640,'#103B38')}${bottle(554,640,'#6f8fe0')}${bottle(590,640,'#f0c25a')}</g>
<g id="plant" transform="translate(70 905)"><g id="leaf" fill="#2f7d5b"><path d="M0 0q-70 -90 -40 -190q50 80 40 190z"/><path d="M0 0q-10 -120 40 -210q34 110 -40 210z" fill="#3b9169"/><path d="M0 0q50 -80 120 -90q-26 82 -120 90z"/></g><path d="M-42 -8h84l-12 100h-60z" fill="#d58a5e"/></g>
<g transform="translate(320 790)">${ELENA}</g><g transform="translate(815 800)">${SARAH}</g>
<circle id="glo" cx="600" cy="1130" r="270" fill="url(#gl)"/>
<g id="far"></g>
<rect x="-300" y="1196" width="1700" height="36" rx="0" fill="#fff"/><rect x="-300" y="1230" width="1700" height="900" fill="url(#tab)"/><rect x="-300" y="1230" width="1700" height="16" fill="#cfc8b6" opacity=".6"/>${[-120,140,400,660,920,1180].map(x=>`<path d="M${x} 1290v800" stroke="#dcd5c5" stroke-width="6"/>`).join('')}
<rect x="452" y="1182" width="480" height="20" rx="10" fill="#f3b7bd"/>
<g id="sarm"></g>
<g><path d="M440 1184v-60q0 -112 118 -112h50q46 0 52 60v112z" fill="url(#lam)"/><path d="M612 1184v-92q0 -42 26 -42q22 0 22 44v90z" id="mouth" fill="#8d8798"/><path d="M466 1080q14 -46 66 -50" stroke="#fff" stroke-width="12" stroke-linecap="round" fill="none"/><rect x="514" y="1092" width="84" height="46" rx="12" fill="#0a2c2a"/><text id="lt" x="556" y="1125" text-anchor="middle" font-family="JetBrains Mono" font-weight="800" font-size="31" fill="#E3F57A">30</text></g>
<g id="ph"><rect x="-42" y="-82" width="84" height="150" rx="17" fill="#15191a"/><rect x="-36" y="-76" width="72" height="138" rx="12" id="phs" fill="#33443f"/><g id="phc"><circle cx="0" cy="-34" r="20" fill="#f3b7bd"/><circle cx="-17" cy="32" r="12" fill="#FF3B30"/><circle cx="17" cy="32" r="12" fill="#34C759"/></g><path d="M-30 68h60l12 14h-84z" fill="#c49a6c"/></g>
<g id="wav" fill="none" stroke="#e4574c" stroke-width="9" stroke-linecap="round"><path d="M-66 -50q-22 38 0 76M-92 -66q-34 54 0 108M66 -50q22 38 0 76M92 -66q34 54 0 108"/></g>
<g id="earm"></g></g></svg>`;
const $=s=>document.getElementById(s),mix=(a,b,p)=>a+(b-a)*p,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const arm=(s,e,w,sl,sk,wd,k=.62)=>{return `<path d="M${s}Q${e} ${w}" stroke="${sk}" stroke-width="${wd*.62}" stroke-linecap="round" fill="none"/><path d="M${s}Q${mix(s[0],e[0],k)} ${mix(s[1],e[1],k)} ${mix(mix(s[0],e[0],k),mix(e[0],w[0],k),k)} ${mix(mix(s[1],e[1],k),mix(e[1],w[1],k),k)}" stroke="${sl}" stroke-width="${wd}" stroke-linecap="round" fill="none"/>`};
const ang=(e,w)=>Math.atan2(w[1]-e[1],w[0]-e[0])*180/Math.PI;
const blink=(t,o)=>((t+o)%2.7)<.12;
function face_(id,shut,px,py,open,brow){$(id+'op').style.display=shut?'none':'';$(id+'cl').style.display=shut?'':'none';$(id+'pu').setAttribute('transform',`translate(${px} ${py})`);$(id+'mo').style.display=open?'':'none';$(id+'sm').style.display=open?'none':'';$(id+'br').setAttribute('transform',`translate(0 ${brow})`)}
const cup=st=>`<g><path d="M34 -26q34 0 32 24t-36 24" fill="none" stroke="#103B38" stroke-width="11"/><path d="M-40 -42h80l-7 84q-2 12 -14 12h-38q-12 0 -14 -12z" fill="#103B38"/><path d="M-40 -42h80l-1 13h-78z" fill="#E3F57A"/></g>`;
window.scene=(t,o)=>{
 const on=t>=o.LAMP&&t<o.NAIL,ring=t>=o.RING&&t<o.ACC,sip=io((t-o.COF)/.55),cof=t>=o.COF,buzz=ring&&((t-o.RING)%.62)<.42;
 // caméra : plan large, puis Elena et son téléphone, puis Elena et son café
 let z=1+.035*t/o.RING,cx=540,cy=880;if(ring||t>=o.RING&&!cof){const p=io((t-o.RING)/.35);z=mix(1.035,1.42,p);cx=mix(540,380,p);cy=mix(880,830,p)}if(cof){const p=(t-o.COF)/2.2;z=1.22+.07*p;cx=425;cy=870}
 $('cam').setAttribute('transform',`translate(540 ${cof?900:900}) scale(${z}) translate(${-cx} ${-cy-20/z})`);
 $('glo').style.opacity=on?.8+.2*Math.sin(t*9):0;$('mouth').setAttribute('fill',on?'#c59bff':'#8d8798');$('lt').textContent=String(o.v).padStart(2,'0');
 $('cld').setAttribute('transform',`translate(${t*9} 0)`);$('boat').setAttribute('transform',`translate(${845+t*3.5} ${474+Math.sin(t*2)*4}) rotate(${Math.sin(t*2)*3})`);$('leaf').setAttribute('transform',`rotate(${Math.sin(t*1.6)*2.5})`);
 const br=Math.sin(t*2.6)*3;
 // Elena
 const look=t<o.RING?[5,3]:!cof?[2,7]:[5,0];
 $('eB').setAttribute('transform',`translate(0 ${br*.4})`);$('eH').setAttribute('transform',`translate(${ring?Math.sin(t*3)*2:0} ${30+br+(ring?-9:0)}) rotate(${t<o.RING?3+Math.sin(t*2)*1.5:cof?mix(0,-6,sip)+Math.sin(t*2)*1.2:-3})`);
 face_('e',cof&&sip>.7||blink(t,1.3),...look,ring&&t<o.RING+.6,ring?-11:0);
 // Sarah (la cliente, main sous la lampe)
 $('sH0').setAttribute('transform',`translate(0 ${28-br*.5})`);$('sH').setAttribute('transform',`translate(0 ${28-br}) rotate(${-3+Math.sin(t*1.9+1)*2})`);
 face_('s',blink(t,.2),t<o.RING?-6:-9,t<o.RING?5:0,cof&&t>o.COF+.5||t>.5&&t<1.3,cof?-6:0);
 const s1=[712,1040+br],e1=[742,1176],w1=[628,1150];$('sarm').innerHTML=arm(s1,[835,1262],[650,1146],'#dd735a','#F6CDB2',84,.5)+`<g transform="translate(618 1150) rotate(180) scale(.95)">${hand('#F6CDB2','#e3ad8d')}</g>`;
 // téléphone sur la table
 $('ph').setAttribute('transform',`translate(${306+(buzz?Math.sin(t*150)*5:0)} 1130) rotate(${-6+(buzz?Math.sin(t*120)*4:0)})`);$('phs').setAttribute('fill',ring?'#6d74b5':'#33443f');$('phc').style.display=ring?'':'none';
 $('wav').setAttribute('transform','translate(306 1130)');$('wav').style.opacity=buzz?.4+.6*Math.abs(Math.sin(t*16)):0;
 // bras d'Elena : posés, puis la tasse monte
 const R=[mix(470,455,sip),mix(1172,1172,sip)];let h=arm([442,1000+br],[500,1150],[425,1168],'#f4efe4','#E3A67B',78)+`<g transform="translate(415 1168) rotate(178) scale(.95)">${hand('#E3A67B','#c98a61')}</g>`;
 const c=cof?[mix(52,300,sip),mix(1146,908+br,sip)]:[52,1146],tilt=cof?mix(0,13,cl((t-o.COF-.55)/.5)):0;
 const w=cof?[c[0]-30,c[1]+22]:[178,1172],e=cof?[mix(60,96,sip),mix(1130,1150,sip)]:[128,1140];
 const cg=`<g transform="translate(${c[0]} ${c[1]}) rotate(${tilt}) scale(${cof?1.05:1})">${cup()}</g>`;
 const st=cof?'':`<g fill="none" stroke="#b9b3a4" stroke-width="7" stroke-linecap="round" opacity=".75">${[-14,14].map((x,i)=>`<path d="M${c[0]+x} ${c[1]-62}q${10*Math.sin(t*4+i)} -18 0 -34t0 -30"/>`).join('')}</g>`;
 h+=cof?cg+arm([198,1000+br],e,w,'#f4efe4','#E3A67B',78)+`<g transform="translate(${w[0]-4} ${w[1]}) rotate(${mix(-4,-14,sip)}) scale(.95)">${hand('#E3A67B','#c98a61')}</g>`:st+cg+arm([198,1000+br],[120,1140],[196,1172],'#f4efe4','#E3A67B',78)+`<g transform="translate(190 1172) rotate(4) scale(.95)">${hand('#E3A67B','#c98a61')}</g>`;
 $('earm').innerHTML=h;
};
// Julia au téléphone, dans une pastille à côté de sa bulle
document.getElementById('jul').innerHTML=`<svg viewBox="-110 -130 220 220"><defs>${G('jb','#a9e0f0','#e9f7f3')}</defs><rect x="-110" y="-130" width="220" height="220" fill="url(#jb)"/><path d="M-110 30h220v60h-220z" fill="#3ea9c6"/><g transform="translate(-6 -14) scale(.74)"><path d="M-98 80c-30 -60 -10 -200 98 -200s128 140 98 200z" fill="#1f1716"/>${head('#C98A5E','#a86d45')}<path d="M-110 130q0 -44 70 -52q40 30 80 0q70 8 70 52z" fill="#f0c25a"/><path d="M-82 10c-8 -80 24 -124 82 -124s90 44 82 124c-10 -44 -34 -70 -82 -70s-72 26 -82 70z" fill="#1f1716"/>${face('j','#C98A5E','#b85e48','#1f1716')}<g transform="rotate(8 84 20)"><rect x="70" y="-26" width="28" height="84" rx="9" fill="#E3F57A" stroke="#fff" stroke-width="4"/></g><path d="M62 44q24 -14 42 -4q6 26 -12 44q-26 10 -34 -8z" fill="#C98A5E"/></g></svg>`;
window.julia=(t,talk)=>face_('j',blink(t,.7),0,0,talk&&(t*7%1)<.55,talk?-3:0);
})();
