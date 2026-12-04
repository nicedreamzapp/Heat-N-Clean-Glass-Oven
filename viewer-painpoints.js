// Pain points (2026-11-29, Matt: "i want to see the pain points in the animation and mark them with pain point icons").
// Shared by viewer-oven.html (#build). Every icon is a real tight spot from
// FAB_PACKAGE_2026-11-28/BUILD_PLAN.md "Tight spots and build challenges (measured)" (# = its row there), pinned at that 3D spot
// and shown on the steps where it matters. Red = pain point, amber = solved but take care. Tap an icon for the note.
// The two insulation markers are markers only (insulation is held off; no insulation geometry is drawn).
import * as THREE from 'three';
import { CSS2DRenderer, CSS2DObject } from 'three/addons/renderers/CSS2DRenderer.js';

const D = Math.PI / 180, P = (r, deg, z) => new THREE.Vector3(r * Math.cos(deg * D), r * Math.sin(deg * D), z);
// steps are 1-based build step numbers (same in both pages); lid: pinned in the lid frame (moves with the lid)
export const PAIN = [
  { id: 'p3', red: 1, steps: [1, 23], pos: P(58, 292.5, 61.66), t: 'Hinge weld nuts 1.74 mm apart (#3)',
    n: 'The two H1 weld nuts inside 01 (286.5° and 298.5°) are only 1.74 mm apart. When 01 arrives from Alice, check both nuts are clean, square and not touching; when you bolt H1 on at step 23, start both M6 x 16 by hand. If Alice needs more room to weld them, H1 has to get wider (tell Alice).',
    z: 'H1 的两颗焊接螺母（01 内 286.5° 和 298.5°）只相距 1.74 mm。01 到货时检查两颗螺母干净、正、不相碰；第 23 步装 H1 时先用手拧进两颗 M6 x 16。如果 Alice 焊接需要更多空间，H1 要做宽（告诉 Alice）。' },
  { id: 'a1', red: 0, steps: [2], pos: P(56, 41.5, 61.66), t: '03 goes in from the bottom (#1)',
    n: '01\'s top weld nuts reach in to r 55.90 and 03 is r 60.65: a 4.75 mm overlap, so 03 can never come from the top. It slides up from the open bottom with only 0.20 mm radial clearance to 01: keep it square as it slides, then stand it on a 25 mm block.',
    z: '01 顶部焊接螺母伸到 r 55.90，03 半径 60.65：从上面差 4.75 mm 进不去，所以 03 从底部往上推，和 01 只有 0.20 mm 间隙：推的时候保持水平，然后放在 25 mm 垫块上。' },
  { id: 'p10s', red: 1, steps: [3, 4], pos: P(64.5, 41.5, 2.15), t: 'Seat spacer loose until bolted (#10)',
    n: 'The ceramic seat spacer is loose (0.40 mm radial clearance over 01) until the 5 seat bolts go in at step 5. Hold it on the hole line while 02 goes over.',
    z: '座圈陶瓷垫环在第 5 步装螺栓之前是松的（和 01 只有 0.40 mm 间隙）。套 02 的时候扶住它，对准孔。' },
  { id: 'p7', red: 1, steps: [5], pos: P(57.5, 41.5, 7.9), t: '03 weld nut 0.58 mm under the wall top (#7)',
    n: 'The 5 seat weld nuts on the 03 wall stop 0.58 mm below the top edge of the wall. No room to spare: when 03 arrives, check every nut sits flat and none stands above the wall top, and start each seat bolt by hand so it finds the thread straight.',
    z: '03 墙上的 5 颗座圈焊接螺母离墙顶只有 0.58 mm。没有余量：03 到货时检查每颗螺母是平的、没有高出墙顶；座圈螺栓先用手拧，让它对正螺纹。' },
  { id: 'a15', red: 0, steps: [6], pos: P(64.5, 113.5, -25.3), t: 'Bottom ring hangs on its bolts (#15)',
    n: 'All 5 ceramic spacer rings are the same 10 mm ring. The bottom one does not touch the 04 floor: lift it about 2.7 mm so its holes line up, then push the first bolt through. The bolts hold it.',
    z: '5 个陶瓷垫环都是同一种 10 mm。底部那个不碰 04 底板：稍微抬起约 2.7 mm 让孔对准，再穿第一颗螺栓。螺栓把它固定住。' },
  { id: 'p2', red: 0, steps: [8, 41], pos: P(56, 181, -27), at: { 8: P(58, 113.5, -24) }, atNote: { 8: 'In this cut view the icon sits on the 113.5° nut at the cut edge; the one nearest an insulator is the 185.5° nut, on the half that is cut away.' }, t: 'Loose nuts 4.6 mm from the Skutt lips (#2)',
    n: 'The two Skutt insulators sit in 04\'s Ø12 holes at r 40 (143° and 182.5°): their Ø22.3 lips are 4.6 mm from the loose bottom nuts, 4.5 mm from the leg screw heads and 4.7 mm from each other. Nut alone, no washer. Turn 01 so its holes line up before it drops in, and check against the real insulators.',
    z: '两个 Skutt 绝缘子装在 04 的 Ø12 孔里，r 40（143° 和 182.5°）：Ø22.3 的边离底部散装螺母 4.6 mm，离脚螺丝头 4.5 mm，彼此相距 4.7 mm。只用螺母，不加垫圈。01 放下去之前转好让孔对齐，并用真的绝缘子核对。' },
  { id: 'p10t', red: 1, steps: [9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21], pos: P(64.5, 41.5, 61.66), t: 'Top spacer loose until the top bolts (#10)',
    n: 'The ceramic top spacer stays loose (0.40 mm radial clearance) until the 5 top bolts go in last at step 22. Keep it on the hole line while the base disk, packing, core and top cap go in.',
    z: '顶部陶瓷垫环在第 22 步最后装顶部螺栓之前是松的（0.40 mm 间隙）。放底盘、加热芯和顶盖时让它保持对准孔。' },
  { id: 'ins0', red: 1, steps: [15], pos: P(24, 30, -12), t: 'Stuff the fabric under the base disk',
    n: 'Before the base disk goes on, stuff ceramic insulation fabric through 03\'s Ø72.5 centre hole and pack it tight with the tool, all the way down to the 04 floor (25.4 mm of room under 03), around the splices and the MG wire slack already down in the chamber (the core still hangs above on its long leads), then level it flat with the 03 seat so the base disk sits level. The 5 loose bottom nuts are already on (step 8), so you won\'t need that hole again.',
    z: '放底盘之前，把陶瓷保温布从 03 的 Ø72.5 中心孔塞进去，用工具压紧，一直到 04 底板（03 下面有 25.4 mm 空间），围住已经拉进空腔的压接管和 MG 线余量弯（加热芯还靠长引线吊在上面），再和 03 座面压平，让底盘放平。5 颗底部散装螺母第 8 步已经装好，这个孔以后不用了。' },
  { id: 'ins1', red: 1, steps: [19], pos: P(56, 20, 0), t: 'Core in, then pack the fabric around it',
    n: 'The core with its wound kanthal is already in (step 17), so now pack: push ceramic insulation fabric down hard into the ring around the base disk and the bottom of the coil (base disk to the 01 wall, 14.6 mm) until it is tight and level with the base disk top, around the 2 beaded leads.',
    z: '加热芯和绕好的康铝丝第 17 步已经装好，现在塞保温：把陶瓷保温布用力压进底盘和线圈底部周围的环（底盘到 01 内壁 14.6 mm），塞紧到和底盘顶面平，围住 2 根带珠引线。' },
  { id: 'ins2', red: 1, steps: [20], pos: P(55, 41.5, 61.66), t: 'Pack tight around the coil, 9.6 mm at the weld nuts',
    n: 'Pack tight with tools around the coil, 9.6 mm at the weld nuts. The gap from the coil to the 01 wall is 14.6 mm, but the 5 top weld nuts (and the 2 hinge nuts) leave only 9.6 mm: work the fabric in around each nut so there are no voids, all the way up under the cap ring, then the top cap goes on.',
    z: '用工具在线圈周围塞紧，焊接螺母处只有 9.6 mm。线圈到 01 内壁 14.6 mm，但 5 颗顶部焊接螺母（和 2 颗合页螺母）处只剩 9.6 mm：在每颗螺母周围塞实，不留空隙，一直塞到顶盖环下面，然后装顶盖。' },
  { id: 'a12', red: 0, steps: [35], lid: 1, pos: P(70, 266, 102.86), t: 'Tight socket room at H2 (#12)',
    n: 'The H2 hinge wing is 7.69 mm from the 257.5° lower lid bolt head (9.99 mm from the 329.5° one). Use a thin-wall 10 mm socket.',
    z: 'H2 合页翼片离 257.5° 的盖子下排螺栓头 7.69 mm（离 329.5° 的 9.99 mm）。用薄壁 10 mm 套筒。' },
];

const CSS = `
.pp{pointer-events:auto;cursor:pointer;padding:4px}
.pp i{width:22px;height:22px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:normal 800 14px -apple-system,sans-serif;color:#fff;box-shadow:0 0 0 2px #fff,0 2px 8px rgba(0,0,0,.35);animation:pppulse 1.4s ease-in-out infinite}
.pp.red i{background:#d62828}.pp.amb i{background:#f2a20c;color:#3a2600}
.pp.sel i{outline:3px solid #1f5fb3;outline-offset:2px}
@keyframes pppulse{0%,100%{transform:scale(1)}50%{transform:scale(1.18)}}
#ppnote{position:absolute;left:12px;right:12px;bottom:58px;max-width:520px;z-index:14;background:#fff;border-radius:9px;padding:9px 12px 10px;font:14px/1.4 -apple-system,"PingFang SC",sans-serif;color:#16181d;box-shadow:0 4px 18px rgba(0,0,0,.2);border-left:5px solid #d62828}
#ppnote.amb{border-left-color:#f2a20c} #ppnote b{display:block;margin-bottom:3px;padding-right:22px} #ppnote button{position:absolute;top:4px;right:6px;border:0;background:none;font-size:18px;cursor:pointer}
#ppnote .zh2{display:none;color:#444;margin-top:4px} body.zhon #ppnote .zh2{display:block}
@media (max-width:700px){ .pp i{width:18px;height:18px;font-size:12px} #ppnote{left:8px;right:8px;bottom:10px;font-size:13px;max-height:45%;overflow:auto} }
.pphide .pp{display:none}`;

export function makePainPoints({ scene, lidFrame, host, goStep, onNote }) {
  const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
  const lr = new CSS2DRenderer(); Object.assign(lr.domElement.style, { position: 'absolute', top: '0', left: '0', pointerEvents: 'none', zIndex: '6' }); host.appendChild(lr.domElement);
  const note = document.createElement('div'); note.id = 'ppnote'; note.style.display = 'none'; host.appendChild(note);
  let on = true, cur = -1, sel = null;
  const icons = PAIN.map(p => { const d = document.createElement('div'); d.className = 'pp ' + (p.red ? 'red' : 'amb'); d.innerHTML = '<i>!</i>'; d.title = p.t;
    const o = new CSS2DObject(d); o.position.copy(p.pos); (p.lid && lidFrame ? lidFrame : scene).add(o); o.visible = false;
    d.addEventListener('pointerdown', e => { e.stopPropagation(); }); d.addEventListener('click', e => { e.stopPropagation(); open(p); });
    return { p, o, d }; });
  function open(p) { sel = p; note.className = p.red ? '' : 'amb';
    note.innerHTML = `<button aria-label="close">✕</button><b>${p.red ? '⚠ Pain point' : '⚠ Take care'}: ${p.t}</b>${p.n}${p.atNote && p.atNote[stepNow] ? ' <i style="color:#555">' + p.atNote[stepNow] + '</i>' : ''}<div class="zh2">${p.z}</div>`;
    note.style.display = ''; note.querySelector('button').onclick = () => close(); icons.forEach(i => i.d.classList.toggle('sel', i.p === p)); if (onNote) onNote(p); }
  function close() { sel = null; note.style.display = 'none'; icons.forEach(i => i.d.classList.remove('sel')); }
  let stepNow = 0;
  function update(stepNo, active = true) { stepNow = stepNo; icons.forEach(i => { i.o.visible = on && active && i.p.steps.includes(stepNo); const at = i.p.at && i.p.at[stepNo]; i.o.position.copy(at || i.p.pos); });
    if (sel && (!on || !active || !sel.steps.includes(stepNo))) close(); }
  const order = PAIN.slice().sort((a, b) => a.steps[0] - b.steps[0]);
  function next() { cur = (cur + 1) % order.length; const p = order[cur]; setOn(true); goStep(p.steps[0]); setTimeout(() => open(p), 60); return p; }
  function setOn(v) { on = v; host.classList.toggle('pphide', !on); if (!on) close(); }
  return { update, next, open, close, setOn, get on() { return on; }, render: (cam) => lr.render(scene, cam), setSize: (w, h) => lr.setSize(w, h), list: PAIN };
}
