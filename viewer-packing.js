// Ceramic insulation fabric, packed tight with a tool (Matt 2026-11-29, approved 4:31 PM "Yes, add them"; 4:33 PM "also the insulation
// will go around the coil and kanthal right before the top cap goes on"). Shared by viewer-oven.html (#build).
// Three packing steps (Matt 6:05 PM: "insulation goes under and on sides"): under the base disk, around it, around the coil. No other insulation (no pre-cut pad, nothing dropped through 03's hole):
//   pack_under: before the base disk: the whole bottom space inside 01 (04 floor up to 03, out to the 01 wall, through 03's hole to the seat).
//   pack_base: right after the ceramic base disk goes onto 03: the ring around the base disk, base disk OD (r 46.25) to the 01 wall (r 60.85),
//              from the 03 floor (z -0.44 inside the r 52 riser, z -5.5 outside it) up to the base disk top (z 4.46).
//   pack_coil: right before the top cap 05: all around the wound core, coil (r 46.85) to the 01 wall (r 60.85) = 14.6 mm (9.6 mm at each
//              weld nut), from the base disk top (z 4.46) up under the 05 ring (z 93.6).
//   pack_lid (Matt 12/1 4:39 AM "there is insulation that needs to go in right before you put the ceramic lid on"): the lid cavity, in the lid frame,
//              packed through 09's Ø77.6 centre opening (r 38.8) with the lid turned over: from the 08 top disk underside (z 129.86) down to the
//              09 pocket top (z 100.7), out to the 09 wall (r 59.85, 06 above it r 60.85); the annulus between the pocket (r 47.2) and the wall
//              down to the 09 plate (z 95.66); the centre opening down to the lid disk face (z 99.9). This one is a group whose children run
//              from local z 0 DOWN (its origin is the 08 underside), so it fills from 08 toward the opening.
// Each is a group whose children run from local z 0 up, so the page can "fill" it by scaling z. makeTool(): the packing tool, animated by the page.
import * as THREE from 'three';

const FAB = 0xf6f1e6;
function ring(ri, ro, z0, h, mat) { const s = new THREE.Shape(); s.absarc(0, 0, ro, 0, Math.PI * 2); const p = new THREE.Path(); p.absarc(0, 0, ri, 0, Math.PI * 2, true); s.holes.push(p);
  const m = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: h, bevelEnabled: false, curveSegments: 72 }), mat); m.position.z = z0; return m; }
function fabricMat() { // fibrous look: a little noise in the colour, matte
  const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); x.fillStyle = '#ece0c4'; x.fillRect(0, 0, 128, 128);
  for (let i = 0; i < 2200; i++) { x.strokeStyle = Math.random() < 0.6 ? 'rgba(255,255,255,0.95)' : 'rgba(120,100,70,0.6)'; x.lineWidth = 0.6 + Math.random();
    const a = Math.random() * 128, b = Math.random() * 128, t = Math.random() * Math.PI, r = 6 + Math.random() * 14; x.beginPath(); x.moveTo(a, b); x.quadraticCurveTo(a + r * Math.cos(t + 0.8), b + r * Math.sin(t + 0.8), a + r * Math.cos(t), b + r * Math.sin(t)); x.stroke(); }   // fluffy fibre wool
  const tex = new THREE.CanvasTexture(c); tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(0.035, 0.035);
  return new THREE.MeshStandardMaterial({ color: 0xf3ead6, map: tex, bumpMap: tex, bumpScale: 3, roughness: 1, metalness: 0, transparent: true, opacity: 0.72, depthWrite: false, side: THREE.DoubleSide, clippingPlanes: [] }); }   // white ceramic fibre wool, see-through so the wiring always shows (Matt 11/29)

export function makePacking() {
  const mat = fabricMat();
  const base = new THREE.Group(); base.position.z = -5.5;           // children are relative to z -5.5
  base.add(ring(46.4, 51.8, -0.44 + 5.5, 4.46 + 0.44, mat), ring(52.2, 60.6, 0, 4.46 + 5.5, mat));
  // under the base disk: 03's Ø72.5 centre hole (r 36.25) and the space below it, from the 04 floor (z -31.7) up to the 03 seat (z -0.44)
  // Matt 8:27 PM "show insulation filling bottom area not just under directly the ceramic": the whole bottom space inside 01, from the 04 floor (z -31.7)
  // up to the underside of 03 (plate z -6.3 out to the 01 wall, under the raised seat r < 52 up to z -1.3) and up through 03's Ø72.5 hole to the seat (z -0.44)
  const under = new THREE.Group(); under.position.z = -31.5;
  under.add(ring(0.5, 60.6, 0, 25.0, mat), ring(0.5, 51.5, 25.0, 5.2, mat), ring(0.5, 36.0, 30.2, 0.86, mat));
  const coil = new THREE.Group(); coil.position.z = 4.46;
  coil.add(ring(47.0, 60.6, 0, 93.6 - 4.46, mat));
  const lid = new THREE.Group(); lid.position.z = 129.8;
  lid.add(ring(0.5, 59.4, 100.75 - 129.8, 129.8 - 100.75, mat), ring(47.6, 59.4, 95.8 - 129.8, 100.75 - 95.8, mat), ring(0.5, 38.5, 99.95 - 129.8, 100.75 - 99.95, mat));
  [under, base, coil, lid].forEach(g => g.traverse(ch => { if (ch.isMesh) { ch.userData.em0 = 0; ch.name = 'fabric'; } }));
  return { under, base, coil, lid, color: FAB };
}
// the packing tool: a flat blade on a round handle, pushed down into the gap at angle a (deg), radius r
export function makeTool(a = 30, r = 54) {
  const g = new THREE.Group(), steel = new THREE.MeshStandardMaterial({ color: 0x8d949c, metalness: 0.7, roughness: 0.35 }), grip = new THREE.MeshStandardMaterial({ color: 0x2b2f35, roughness: 0.7 });
  const blade = new THREE.Mesh(new THREE.BoxGeometry(14, 2, 60), steel); blade.position.z = 30;
  const shaft = new THREE.Mesh(new THREE.CylinderGeometry(2.5, 2.5, 50, 16), steel); shaft.rotation.x = Math.PI / 2; shaft.position.z = 85;
  const handle = new THREE.Mesh(new THREE.CylinderGeometry(6, 6, 45, 20), grip); handle.rotation.x = Math.PI / 2; handle.position.z = 132;
  g.add(blade, shaft, handle); g.rotation.z = (a + 90) * Math.PI / 180; g.userData.base = new THREE.Vector3(r * Math.cos(a * Math.PI / 180), r * Math.sin(a * Math.PI / 180), 0);
  g.visible = false; return g; }
