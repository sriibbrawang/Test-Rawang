// Shared scene for the 'Tiga Sahabat' role-play videos (Pelajaran 2).
// Each page defines TOTAL, FREEZE and a render(T) that calls these helpers.
const $ = id => document.getElementById(id);
const cl = (a, b, x) => Math.max(a, Math.min(b, x));
const ease = x => x < .5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2;
const pop = (t, t0, d = .35) => { const x = cl(0, 1, (t - t0) / d); const s = 1.70158 * 1.4; return x >= 1 ? 1 : 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2) };
const win = (t, a, b) => t >= a && t < b;

const SCENE = `
<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ED8EC"/><stop offset="1" stop-color="#E4F5F1"/></linearGradient>
 <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF3C4"/><stop offset="1" stop-color="#F6E3A6"/></linearGradient>
</defs>
<rect width="1920" height="1080" fill="url(#sky)"/>
<circle cx="300" cy="150" r="70" fill="#F7D23E"/>
<g fill="#FFFFFF" opacity=".9">
 <g id="cl1"><ellipse cx="0" cy="0" rx="110" ry="36"/><ellipse cx="50" cy="-22" rx="70" ry="34"/></g>
 <g id="cl2"><ellipse cx="0" cy="0" rx="90" ry="30"/><ellipse cx="-40" cy="-18" rx="56" ry="28"/></g>
</g>
<path d="M0 700 C200 610 380 640 560 690 C720 620 900 640 1080 700 L1080 760 L0 760 Z" fill="#B7DDB0"/>
<g fill="#7DBB86"><circle cx="120" cy="690" r="60"/><circle cx="200" cy="700" r="46"/><circle cx="640" cy="690" r="56"/><circle cx="720" cy="705" r="40"/></g>
<rect x="114" y="720" width="14" height="60" fill="#8B5A3C"/><rect x="634" y="720" width="14" height="60" fill="#8B5A3C"/>
<rect x="0" y="760" width="1920" height="320" fill="#9FD3A2"/>
<rect x="0" y="760" width="1920" height="14" fill="#86C48A"/>
<path d="M0 900 L1920 900 L1920 1000 L0 1000 Z" fill="#E8DCC0"/>
<path d="M0 900 L1920 900" stroke="#D4C49E" stroke-width="6"/>
<g id="house">
 <rect x="1120" y="400" width="720" height="500" fill="url(#wall)" stroke="#0E5459" stroke-width="8"/>
 <path d="M1080 410 L1480 200 L1880 410 Z" fill="#C23B3E" stroke="#0E5459" stroke-width="8" stroke-linejoin="round"/>
 <path d="M1160 395 L1480 235 L1800 395" fill="none" stroke="#A52F33" stroke-width="10"/>
 <rect x="1640" y="500" width="150" height="150" rx="10" fill="#BFE6F2" stroke="#0E5459" stroke-width="8"/>
 <path d="M1715 500 V650 M1640 575 H1790" stroke="#0E5459" stroke-width="6"/>
 <rect x="1630" y="650" width="170" height="16" fill="#0E5459"/>
 <rect x="1300" y="520" width="230" height="380" fill="#6E4329"/>
 <rect x="1314" y="534" width="202" height="366" fill="#3A2416"/>
 <g id="amin"></g>
 <g id="door"><rect x="1314" y="534" width="202" height="366" rx="8" fill="#B9844F" stroke="#6E4329" stroke-width="6"/>
  <rect x="1340" y="560" width="150" height="130" rx="10" fill="none" stroke="#8B5A3C" stroke-width="6"/>
  <rect x="1340" y="720" width="150" height="150" rx="10" fill="none" stroke="#8B5A3C" stroke-width="6"/>
  <circle cx="1490" cy="720" r="11" fill="#F7D23E" stroke="#6E4329" stroke-width="3"/></g>
 <rect x="1280" y="890" width="270" height="22" rx="6" fill="#8aa"/>
 <rect x="1570" y="830" width="80" height="70" rx="6" fill="#8B5A3C"/>
 <ellipse cx="1594" cy="826" rx="18" ry="7" fill="#2E8B57"/><ellipse cx="1628" cy="826" rx="18" ry="7" fill="#2E8B57"/>
 <path d="M1760 840 L1800 840 L1792 900 L1768 900 Z" fill="#C23B3E"/>
 <g stroke="#2E8B57" stroke-width="8" stroke-linecap="round"><path d="M1780 840 L1760 770"/><path d="M1780 840 L1784 760"/><path d="M1780 840 L1806 780"/></g>
 <circle cx="1415" cy="485" r="26" fill="#FFFFFF" stroke="#0E5459" stroke-width="5"/>
 <text x="1415" y="497" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="34" fill="#0E5459">٧</text>
</g>
<g fill="#FFFFFF" stroke="#C9B98E" stroke-width="3"><rect x="0" y="830" width="1080" height="12"/><rect x="0" y="860" width="1080" height="12"/></g>
<g id="posts"></g>
<g id="kids"></g>`;

function kid(id, o) {
 return `<g id="${id}"><g class="b">
 <g class="lb"><rect x="-14" y="0" width="26" height="110" rx="12" fill="${o.pants}"/><ellipse cx="6" cy="112" rx="24" ry="12" fill="#1D2B2C"/></g>
 <g class="ab"><rect x="-12" y="0" width="24" height="96" rx="12" fill="${o.shirtD}"/><circle cx="0" cy="98" r="14" fill="${o.skinD}"/></g>
 <rect x="-50" y="-170" width="100" height="160" rx="36" fill="${o.shirt}"/>
 <rect x="-50" y="-30" width="100" height="40" rx="12" fill="${o.pants}"/>
 <g class="hd"><circle cx="6" cy="-226" r="62" fill="${o.skin}"/>
  ${o.tudung ? `<path d="M-66 -228 Q-66 -306 8 -306 Q80 -306 80 -228 L84 -150 Q8 -120 -70 -150Z" fill="${o.tudung}"/><ellipse cx="16" cy="-222" rx="50" ry="56" fill="${o.skin}"/>` : `<path d="M-58 -236 Q-50 -296 10 -294 Q60 -292 68 -240 Q40 -262 6 -262 Q-30 -262 -58 -236Z" fill="#1D2B2C"/>`}
  ${o.cap ? `<path d="M-50 -250 L-46 -300 Q6 -318 60 -300 L64 -250 Q6 -262 -50 -250Z" fill="${o.cap}" stroke="#C9B98E" stroke-width="${o.cap === '#FFFFFF' ? 3 : 0}"/>` : ''}
  <circle cx="34" cy="-226" r="7" fill="#1D2B2C"/><path class="mo" d="M28 -196 Q42 -188 54 -200" stroke="#7A3434" stroke-width="6" fill="none" stroke-linecap="round"/>
  ${o.mus ? `<path d="M26 -206 Q42 -214 58 -206" stroke="#1D2B2C" stroke-width="8" fill="none" stroke-linecap="round"/>` : ''}
  <circle class="ck" cx="52" cy="-212" r="9" fill="#F2A0A0" opacity=".6"/>${o.tudung ? '' : `<ellipse cx="-30" cy="-222" rx="12" ry="16" fill="${o.skinD}"/>`}</g>
 <g class="lf"><rect x="-14" y="0" width="26" height="110" rx="12" fill="${o.pants}"/><ellipse cx="6" cy="112" rx="24" ry="12" fill="#1D2B2C"/></g>
 ${o.dress ? `<path d="M-50 -40 L52 -40 L66 100 L-64 100Z" fill="${o.dress}"/>` : ''}
 <g class="af"><rect x="-12" y="0" width="24" height="96" rx="12" fill="${o.shirt}" stroke="${o.shirtD}" stroke-width="3"/><circle cx="0" cy="98" r="14" fill="${o.skin}"/>
  ${o.bag ? `<g class="bag" transform="translate(0 100)"><path d="M-6 0 L-30 24 M6 0 L26 24" stroke="#A9C9E8" stroke-width="5"/><path d="M-40 20 Q0 10 40 20 L34 90 Q0 104 -34 90Z" fill="#CFE6F7" opacity=".9" stroke="#8FB6D8" stroke-width="3"/>
   <g fill="#7DBB3B" stroke="#4E8A22" stroke-width="2"><circle cx="-16" cy="70" r="15"/><circle cx="12" cy="72" r="15"/><circle cx="-2" cy="50" r="15"/><circle cx="20" cy="46" r="13"/></g></g>` : ''}
  ${o.phone ? `<g class="phone" opacity="0" transform="translate(0 100) rotate(90)"><rect x="-20" y="-34" width="40" height="68" rx="8" fill="#1D2B2C"/><rect x="-15" y="-26" width="30" height="50" rx="3" fill="#8FD3E8"/></g>` : ''}
  ${o.watch ? `<rect x="-15" y="74" width="30" height="16" rx="5" fill="#1D2B2C"/><circle cx="0" cy="82" r="9" fill="#F7D23E" stroke="#1D2B2C" stroke-width="3"/>` : ''}</g>
 </g></g>`
}

const K = [
 { id: 'kA', shirt: '#3B82C4', shirtD: '#2D6699', pants: '#5A2E2E', skin: '#E3B48F', skinD: '#C9966F', cap: '#1D2B2C', phone: true, x: 1200, y: 815 },
 { id: 'kB', shirt: '#2E9B57', shirtD: '#237545', pants: '#1D2B2C', skin: '#D9A77F', skinD: '#BB8A63', cap: null, bag: true, x: 1010, y: 822 },
 { id: 'kC', shirt: '#F2A33A', shirtD: '#C9822A', pants: '#2E5A3E', skin: '#E8BE98', skinD: '#CDA07A', cap: '#0E5459', watch: true, x: 825, y: 829 }];
const AMIN = { id: 'kM', shirt: '#7B5EA7', shirtD: '#5E4785', pants: '#1D2B2C', skin: '#D9A77F', skinD: '#BB8A63', cap: '#FFFFFF' };
let parts = [], amin = null;
const grab = g => ({ mo: g.querySelector('.mo'), ck: g.querySelector('.ck'), g, lf: g.querySelector('.lf'), lb: g.querySelector('.lb'), af: g.querySelector('.af'), ab: g.querySelector('.ab'), hd: g.querySelector('.hd'), phone: g.querySelector('.phone') });

function buildScene() {
 $('sc').innerHTML = SCENE;
 let ps = ''; for (let x = 20; x < 1080; x += 60) ps += `<rect x="${x}" y="810" width="22" height="80" rx="4" fill="#FFFFFF" stroke="#C9B98E" stroke-width="3"/>`;
 $('posts').innerHTML = ps;
 $('kids').innerHTML = K.slice().reverse().map(k => kid(k.id, k)).join('');
 $('amin').innerHTML = kid(AMIN.id, AMIN);
 parts = K.map(k => grab($(k.id)));
 amin = grab($('kM'));
}

// o: {x, y, walk (bool), ph (phase), face (1|-1), af, ab, hr, s (scale)}
function pose(p, o) {
 const walking = !!o.walk; const sw = walking ? Math.sin(o.ph) * 26 : 0; const bob = walking ? Math.abs(Math.sin(o.ph)) * -8 : 0;
 const s = o.s || 1.25, f = o.face || 1;
 p.g.setAttribute('transform', `translate(${o.x} ${o.y + bob}) scale(${s * f} ${s})`);
 p.lf.setAttribute('transform', `translate(4 0) rotate(${-sw})`); p.lb.setAttribute('transform', `translate(-6 0) rotate(${sw})`);
 const af = (o.af !== undefined ? o.af : 0) + sw * .8 * (o.swingArms === false ? 0 : 1);
 const ab = (o.ab !== undefined ? o.ab : 0) - sw * .8;
 p.af.setAttribute('transform', `translate(18 -150) rotate(${af})`); p.ab.setAttribute('transform', `translate(-26 -150) rotate(${ab})`);
 p.hd.setAttribute('transform', `rotate(${o.hr || 0} 6 -170)`);
}

function clouds(t) { $('cl1').setAttribute('transform', `translate(${520 + t * 14} 150)`); $('cl2').setAttribute('transform', `translate(${1280 + t * 9} 110)`) }

function bubble(id, t, a, b, left, top) {
 const e = $(id); const s = win(t, a, b) ? pop(t, a) : 0;
 if (left !== null) e.style.left = left + 'px'; e.style.top = top + 'px'; e.style.transform = `scale(${s})`; e.style.opacity = s > 0 ? 1 : 0;
}

function titleCard(T) {
 const tt = $('title'); tt.style.opacity = cl(0, 1, 1 - (T - 2.6) / .6); tt.style.display = T > 3.3 ? 'none' : 'flex';
 const ta = tt.children; ta[0].style.transform = `scale(${pop(T, .2, .5)})`; ta[1].style.opacity = cl(0, 1, (T - .8) / .4); ta[2].style.transform = `scale(${pop(T, 1.3, .4)})`;
}

function freezeCard(T, FREEZE) {
 const f = cl(0, 1, (T - FREEZE) / .35);
 $('dim').style.opacity = f; $('pause').style.transform = `scale(${T >= FREEZE ? pop(T, FREEZE, .4) : 0})`;
 $('q').querySelector('.t').style.transform = `scale(${T >= FREEZE + .7 ? pop(T, FREEZE + .7, .5) : 0})`;
 $('q').querySelector('.s').style.opacity = cl(0, 1, (T - (FREEZE + 2.2)) / .6);
 $('sc').style.filter = `saturate(${1 - f * .5})`;
}

// mouth: 'smile' | 'frown' | 'o' (surprised or yawning) | 'flat'
function mouth(p, m) {
 const D = { smile: 'M28 -196 Q42 -188 54 -200', frown: 'M28 -190 Q42 -202 54 -190', flat: 'M30 -194 L52 -194', o: 'M41 -204 a9 11 0 1 0 0.1 0' };
 p.mo.setAttribute('d', D[m] || D.smile); p.mo.setAttribute('fill', m === 'o' ? '#7A3434' : 'none');
}
