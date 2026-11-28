// "The hard part" (2026-11-28, later plan), shared by viewer-oven.html and viewer-oven-build.html.
// 01's bottom bolt row has NO weld nuts, so Support Ring 03 (OD r 60.65) slides UP into Inner Wall Tube 01 from its open
// bottom, past the bare bottom holes, to its seat holes. It can never come from the top: 01's top + hinge weld nuts reach
// in to r 55.90. Shown cut in half, 01 + 03 only: 03 rises from below and glows green when it reaches the seat line.
import * as THREE from 'three';

export function makeHardPart({ byF, scene, host, cam, canvas, avoidTop = () => 0, avoidBottom = () => 0 }) {
  const i01 = byF['01'], i03 = byF['03']; if (!i01 || !i03) return null;
  let b03 = null; i03.m.traverse(ch => { if (ch.isMesh && ch.name === 'body') b03 = ch; });
  if (!b03) return null;
  const GREEN = 0x1f8a3a, A = 41.5 * Math.PI / 180;
  // green arrow under 03, pointing up, drawn over everything
  const arrow = new THREE.Group(); const am = new THREE.MeshBasicMaterial({ color: GREEN, depthTest: false });
  const ALEN = 34; const shaft = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.1, ALEN - 8, 10), am); shaft.position.y = (ALEN - 8) / 2;
  const head = new THREE.Mesh(new THREE.ConeGeometry(3.6, 9, 14), am); head.position.y = ALEN - 8 + 4.5;
  arrow.add(shaft, head); arrow.children.forEach(o => o.renderOrder = 30); arrow.visible = false; scene.add(arrow);
  arrow.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(0, 0, 1));
  const lab = document.createElement('div');
  lab.style.cssText = 'position:absolute;z-index:12;display:none;pointer-events:none;background:#fff;border:3px solid #1f8a3a;border-radius:9px;padding:5px 9px;font:bold 15px -apple-system,"PingFang SC",sans-serif;color:#14692b;line-height:1.3;box-shadow:0 3px 12px rgba(0,0,0,.18);max-width:calc(100% - 16px)';
  lab.innerHTML = '03 slides up from the bottom: no nuts on the bottom row<span class="zh"><br>03 从底部往上推进去：底圈没有螺母</span>';
  host.appendChild(lab);
  function place(p) { cam.updateMatrixWorld(); const s = p.clone().project(cam);
    const W = canvas.clientWidth, H = canvas.clientHeight, lw = lab.offsetWidth, lh = lab.offsetHeight;
    let x = (s.x + 1) / 2 * W - lw / 2, y = (1 - s.y) / 2 * H + 10;
    x = Math.max(8, Math.min(W - 8 - lw, x)); y = Math.max(avoidTop(), Math.min(H - avoidBottom() - lh, y));
    lab.style.left = x + 'px'; lab.style.top = y + 'px'; }
  const pulse = (u, hz = 1.2) => 0.5 + 0.5 * Math.cos(2 * Math.PI * u * hz);
  let on = false;
  function off() { on = false; arrow.visible = false; lab.style.display = 'none'; }
  // kind 'slide', u = seconds into the step. Call after the step's own emissive/visibility is set, and after the camera.
  function apply(kind, u) {
    on = true; i01.g.visible = i03.g.visible = true; i01.g.position.set(0, 0, 0);
    const T0 = 0.3, T1 = 2.6;
    const e = u <= T0 ? 0 : u >= T1 ? 1 : 1 - Math.pow(1 - (u - T0) / (T1 - T0), 3), dz = -160 * (1 - e);
    i03.g.position.set(0, 0, dz);
    const seat = u >= T1;
    b03.material.emissive.setHex(seat ? 0x22dd44 : 0).multiplyScalar(seat ? 0.25 + 0.35 * pulse(u - T1) : 1);
    arrow.visible = !seat; arrow.position.set(52 * Math.cos(A), 52 * Math.sin(A), dz - 6.3 - ALEN - 4);
    lab.style.display = '';
    place(new THREE.Vector3(0, 0, -40));
  }
  return { apply, off, get on() { return on; } };
}
