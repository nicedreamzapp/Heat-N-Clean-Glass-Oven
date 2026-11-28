// "The hard part" (2026-11-28), shared by viewer-oven.html and viewer-oven-build.html.
// Support Ring 03 (OD r 60.65) cannot pass Inner Wall Tube 01's welded nuts (they reach in to r 55.90, 4.75 mm overlap).
//   clash: 01 with ALL its weld nuts, 03 drops from above and stops on the top nuts; those nuts + 03 glow red.
//   fix:   01 with only its bottom nuts, 03 drops in and seats (green), then the top + hinge nuts are welded on (flash).
// The top + hinge nuts are split out of 01's "weldnuts" mesh here, so they stay part of 01 (never fly in loose).
import * as THREE from 'three';

export function makeHardPart({ byF, scene, host, cam, canvas, avoidTop = () => 0, avoidBottom = () => 0 }) {
  const i01 = byF['01'], i03 = byF['03']; if (!i01 || !i03) return null;
  let wn = null; i01.m.traverse(ch => { if (ch.isMesh && ch.name.startsWith('weldnuts')) wn = ch; });
  let b03 = null, n03 = null; i03.m.traverse(ch => { if (ch.isMesh && ch.name === 'body') b03 = ch; if (ch.isMesh && ch.name.startsWith('weldnuts')) n03 = ch; });
  if (!wn || !b03) return null;
  // split 01's weld nuts: bottom row (z -24) stays in wn, top row + hinge pair (z 61.66) go to a new mesh in the same part
  wn.updateMatrixWorld(true);
  const g = wn.geometry, pos = g.attributes.position, idx = g.index, n = idx ? idx.count : pos.count, lo = [], hi = [], v = new THREE.Vector3();
  for (let i = 0; i < n; i += 3) { const ix = [0, 1, 2].map(k => idx ? idx.getX(i + k) : i + k); let z = 0;
    ix.forEach(a => { v.fromBufferAttribute(pos, a).applyMatrix4(wn.matrixWorld); z += v.z / 3; }); (z < 20 ? lo : hi).push(...ix); }
  const gl = g.clone(); gl.setIndex(lo); const gh = g.clone(); gh.setIndex(hi);
  wn.geometry = gl;
  const top = new THREE.Mesh(gh, wn.material.clone()); top.name = 'weldnuts_top'; top.userData.em0 = wn.userData.em0;
  top.position.copy(wn.position); top.quaternion.copy(wn.quaternion); top.scale.copy(wn.scale); wn.parent.add(top);
  gh.computeBoundingBox(); const nutTop = gh.boundingBox.max.z;            // 67.43, top corner of the top nuts
  const stop = nutTop - i03.bb.min.z;                                     // 03 drops this far down and no further (bottom on the nuts)
  const c03 = b03.material.color.getHex(), cWN = top.material.color.getHex();
  const nut03 = (hex, em) => { if (!n03) return; n03.material.color.setHex(hex); if (em !== undefined) n03.material.emissive.copy(em); };
  const RED = 0xe01010, A = 41.5 * Math.PI / 180;
  // the nut 03 lands on that faces the camera in the cut view (41.5°, top row)
  const anchor = new THREE.Vector3(58.6 * Math.cos(A), 58.6 * Math.sin(A), nutTop);
  // red arrow at the clash, drawn over everything
  const arrow = new THREE.Group(); const am = new THREE.MeshBasicMaterial({ color: RED, depthTest: false });
  const ALEN = 34; const shaft = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.1, ALEN - 8, 10), am); shaft.position.y = 8 + (ALEN - 8) / 2;
  const head = new THREE.Mesh(new THREE.ConeGeometry(3.6, 9, 14), am); head.rotation.x = Math.PI; head.position.y = 4.5;
  arrow.add(shaft, head); arrow.children.forEach(o => o.renderOrder = 30); arrow.visible = false; scene.add(arrow);
  const tail = new THREE.Vector3();
  // HTML label, follows the arrow tail on screen and never goes under the step card / key
  const lab = document.createElement('div');
  lab.style.cssText = 'position:absolute;z-index:12;display:none;pointer-events:none;background:#fff;border:3px solid #e01010;border-radius:9px;padding:5px 9px;font:bold 15px -apple-system,"PingFang SC",sans-serif;color:#b00000;line-height:1.3;box-shadow:0 3px 12px rgba(0,0,0,.18);max-width:calc(100% - 16px)';
  host.appendChild(lab); let labKind = '';
  const TXT = { clash: ['03 hits the welded nuts (4.75 mm too wide)', '03 被焊好的螺母挡住（宽 4.75 mm）'],
                fix: ['Fix: shop puts 03 in, then welds the top nuts', '解决：工厂先放进 03，再焊顶部螺母'] };
  function setLabel(kind) { if (labKind === kind) return; labKind = kind;
    lab.style.borderColor = kind === 'fix' ? '#1f8a3a' : '#e01010'; lab.style.color = kind === 'fix' ? '#14692b' : '#b00000';
    lab.innerHTML = `${TXT[kind][0]}<span class="zh"><br>${TXT[kind][1]}</span>`; }
  function place(p) { cam.updateMatrixWorld(); const s = p.clone().project(cam);
    const W = canvas.clientWidth, H = canvas.clientHeight, lw = lab.offsetWidth, lh = lab.offsetHeight;
    let x = (s.x + 1) / 2 * W - lw / 2, y = (1 - s.y) / 2 * H - lh - 6;
    x = Math.max(8, Math.min(W - 8 - lw, x)); y = Math.max(avoidTop(), Math.min(H - avoidBottom() - lh, y));
    lab.style.left = x + 'px'; lab.style.top = y + 'px'; }
  const pulse = (u, hz = 1.6) => 0.5 + 0.5 * Math.cos(2 * Math.PI * u * hz);
  function off() { top.visible = true; top.material.color.setHex(cWN); b03.material.color.setHex(c03); nut03(cWN);
    arrow.visible = false; lab.style.display = 'none'; labKind = ''; }
  // kind 'clash' | 'fix', u = seconds into the step. Call after the step's own emissive/visibility is set, and after the camera.
  function apply(kind, u) {
    i01.g.visible = i03.g.visible = true; i01.g.position.set(0, 0, 0);
    let dz;
    if (kind === 'clash') {
      const T = 1.4; dz = u < T ? 160 - (160 - stop) * (u / T) ** 2 : stop + (u < T + 0.3 ? 4 * Math.sin(Math.PI * (u - T) / 0.3) : 0);
      top.visible = true;
      const hit = u >= T, k = hit ? 0.55 + 0.45 * pulse(u - T) : 0;
      b03.material.color.setHex(hit ? RED : c03); top.material.color.setHex(hit ? RED : cWN);
      b03.material.emissive.setHex(hit ? 0xff0000 : 0).multiplyScalar(k * 0.55);
      top.material.emissive.setHex(hit ? 0xff0000 : top.userData.em0).multiplyScalar(hit ? k * 0.7 : 1);
      nut03(hit ? RED : cWN, hit ? b03.material.emissive : undefined);   // the whole of 03 (ring + its own nuts) reads red
      arrow.visible = hit;
      if (hit) { lab.style.display = ''; setLabel('clash'); }
      else lab.style.display = 'none';
    } else {
      const T0 = 0.3, T1 = 2.3, TW = 3.7;
      const e = u <= T0 ? 0 : u >= T1 ? 1 : 1 - Math.pow(1 - (u - T0) / (T1 - T0), 3); dz = 160 * (1 - e);
      b03.material.color.setHex(c03); top.material.color.setHex(cWN); nut03(cWN);
      const seat = u >= T1 && u < TW + 0.2;
      b03.material.emissive.setHex(seat ? 0x22dd44 : 0).multiplyScalar(seat ? 0.25 + 0.35 * pulse(u - T1, 1.2) : 1);
      top.visible = u >= TW;
      if (top.visible) { const f = Math.min(1, (u - TW) / 1.0);   // weld flash: white-hot, fading to the orange nut colour
        top.material.emissive.setRGB(1, 0.95, 0.7).multiplyScalar(1 - f).add(new THREE.Color(top.userData.em0).multiplyScalar(f)); }
      arrow.visible = false; lab.style.display = ''; setLabel('fix');
    }
    i03.g.position.set(0, 0, dz);
    // arrow: from above and toward the camera, pointing down at the nut 03 sits on
    tail.copy(anchor).add(new THREE.Vector3(0, 0, ALEN + 4));
    arrow.position.copy(anchor); arrow.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(0, 0, 1));
    if (lab.style.display !== 'none') place(kind === 'clash' ? tail : anchor.clone().add(new THREE.Vector3(0, 0, 40)));
  }
  return { apply, off, top, stop };
}
