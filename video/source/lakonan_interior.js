// Amin's living room, shared by the inside-the-house role-play videos.
// night=true gives a dark window and open door with a moon and stars.
function interiorSVG(night) {
 const sky = night ? '#1B2B4F' : '#BFE6F2', grass = night ? '#2F4A3A' : '#9FD3A2';
 const sun = night ? `<circle cx="200" cy="240" r="30" fill="#F4F1D0"/><circle cx="214" cy="232" r="26" fill="${sky}"/><g fill="#F4F1D0"><circle cx="370" cy="220" r="4"/><circle cx="330" cy="300" r="3"/><circle cx="410" cy="400" r="4"/><circle cx="170" cy="400" r="3"/></g>`
  : `<circle cx="190" cy="230" r="26" fill="#F7D23E"/><ellipse cx="380" cy="250" rx="46" ry="16" fill="#FFFFFF"/>`;
 return `<defs><linearGradient id="wl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${night ? '#F3E4B5' : '#FFF6D6'}"/><stop offset="1" stop-color="${night ? '#E2C987' : '#F6E3A6'}"/></linearGradient></defs>
<rect width="1920" height="800" fill="url(#wl)"/>
<rect y="770" width="1920" height="30" fill="#C9A577"/>
<rect y="800" width="1920" height="280" fill="#D9B382"/>
<g stroke="#C79F6E" stroke-width="4"><path d="M0 880 H1920 M0 970 H1920"/><path d="M300 800 V880 M800 880 V970 M1300 800 V880 M1600 880 V970 M500 970 V1080 M1100 970 V1080"/></g>
<rect x="120" y="170" width="330" height="300" rx="14" fill="${sky}" stroke="#0E5459" stroke-width="10"/>
${sun}
<path d="M285 170 V470 M120 320 H450" stroke="#0E5459" stroke-width="8"/>
<path d="M100 160 H470 V200 Q285 230 100 200Z" fill="#2E9B57"/>
<circle cx="960" cy="200" r="96" fill="#FFFFFF" stroke="#0E5459" stroke-width="12"/>
<g stroke="#0E5459" stroke-width="6" stroke-linecap="round"><path d="M960 116 V132"/><path d="M960 268 V284"/><path d="M876 200 H892"/><path d="M1028 200 H1044"/></g>
<path id="hh" d="M960 200 L960 148" stroke="#0E5459" stroke-width="12" stroke-linecap="round"/>
<path id="mh" d="M960 200 L960 124" stroke="#C23B3E" stroke-width="8" stroke-linecap="round"/>
<circle cx="960" cy="200" r="10" fill="#F7D23E"/>
<rect x="1330" y="150" width="300" height="200" rx="10" fill="#0E5459" stroke="#B9844F" stroke-width="12"/>
<rect x="1356" y="176" width="248" height="148" rx="6" fill="none" stroke="#F7D23E" stroke-width="4"/>
<rect x="1690" y="380" width="200" height="420" fill="#6E4329"/>
<rect x="1704" y="394" width="172" height="406" fill="${sky}"/>
<rect x="1704" y="700" width="172" height="100" fill="${grass}"/>
<path d="M1704 394 L1650 410 L1650 820 L1704 800Z" fill="#B9844F" stroke="#6E4329" stroke-width="5"/>
<rect x="90" y="560" width="620" height="160" rx="40" fill="#C23B3E"/>
<rect x="60" y="640" width="680" height="150" rx="40" fill="#D7504F"/>
<rect x="60" y="600" width="80" height="190" rx="36" fill="#A52F33"/><rect x="660" y="600" width="80" height="190" rx="36" fill="#A52F33"/>
<rect x="100" y="790" width="20" height="30" fill="#6E4329"/><rect x="680" y="790" width="20" height="30" fill="#6E4329"/>
<rect x="1380" y="690" width="200" height="22" rx="8" fill="#8B5A3C"/><rect x="1400" y="712" width="18" height="108" fill="#8B5A3C"/><rect x="1542" y="712" width="18" height="108" fill="#8B5A3C"/>
<ellipse cx="1480" cy="684" rx="80" ry="14" fill="#FFFFFF" stroke="#C9B98E" stroke-width="3"/>
<g fill="#7DBB3B" stroke="#4E8A22" stroke-width="2"><circle cx="1450" cy="668" r="15"/><circle cx="1480" cy="664" r="15"/><circle cx="1510" cy="668" r="15"/><circle cx="1465" cy="648" r="14"/><circle cx="1495" cy="648" r="14"/></g>
<g id="people"></g>`;
}
function setClock(h, m) {
 $('hh').setAttribute('transform', `rotate(${(h + m / 60) * 30} 960 200)`); $('mh').setAttribute('transform', `rotate(${m * 6} 960 200)`);
}
const MAK = { shirt: '#3E8E9A', shirtD: '#2F6F78', pants: '#2F6F78', dress: '#3E8E9A', skin: '#E3B48F', skinD: '#C9966F', tudung: '#E58FA8', cap: null };
const ALI = { shirt: '#D9483B', shirtD: '#B23A2F', pants: '#2D3E66', skin: '#D9A77F', skinD: '#BB8A63', cap: null };
const AYAH = { shirt: '#5D7F9E', shirtD: '#47647D', pants: '#3A3A3A', skin: '#C9966F', skinD: '#A97A55', cap: '#1D2B2C', mus: true };
// little effects layer: hearts, stars, a light bulb, z's and sweat drops
function heart(x, y, s, o) { return `<path transform="translate(${x} ${y}) scale(${s})" d="M0 12 C-26 -8 -14 -30 0 -16 C14 -30 26 -8 0 12Z" fill="#E2475F" opacity="${o}"/>` }
function star(x, y, s, o) { return `<path transform="translate(${x} ${y}) scale(${s})" d="M0 -30 L8 -8 L30 0 L8 8 L0 30 L-8 8 L-30 0 L-8 -8Z" fill="#F7D23E" stroke="#C9A21A" stroke-width="2" opacity="${o}"/>` }
function bulb(x, y, s) { return `<g transform="translate(${x} ${y}) scale(${s})"><g stroke="#F7D23E" stroke-width="8" stroke-linecap="round"><path d="M0 -70 V-90"/><path d="M50 -50 L64 -64"/><path d="M-50 -50 L-64 -64"/><path d="M66 0 H86"/><path d="M-66 0 H-86"/></g><circle r="44" fill="#FFE36E" stroke="#C9A21A" stroke-width="5"/><rect x="-20" y="38" width="40" height="30" rx="6" fill="#8aa"/></g>` }
function drop(x, y, o) { return `<path transform="translate(${x} ${y})" d="M0 -18 Q12 0 0 10 Q-12 0 0 -18Z" fill="#8FD3E8" stroke="#3B82C4" stroke-width="2" opacity="${o}"/>` }
