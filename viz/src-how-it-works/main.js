import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { CSS2DRenderer, CSS2DObject } from 'three/examples/jsm/renderers/CSS2DRenderer.js';
import RAYS from './rays_v21.json';
import THERM from './thermal.json';

// ---------- geometry constants (cm, y up; sim z -> y) ----------
const NODES = RAYS.nodes;               // [[z, r], ...] v2.1 funnel
const BASE_T = 0.3;                      // base disc thickness; device floor at y = BASE_T
const CUP_R0 = 2.75, CUP_R1 = 3.75, CUP_H = 10, WATER_H = 3.69, SLEEVE_H = 4;
const cupR = (y) => CUP_R0 + (CUP_R1 - CUP_R0) * y / CUP_H;
const rAt = (z) => { for (let i = 0; i < NODES.length - 1; i++) { const [z0, r0] = NODES[i], [z1, r1] = NODES[i + 1]; if (z <= z1 || i === NODES.length - 2) return r0 + (r1 - r0) * (z - z0) / (z1 - z0); } };
const ZTOP = NODES[NODES.length - 1][0];
let H = 50;                              // bulb bottom above table

// ---------- renderer / scene ----------
const dark = matchMedia('(prefers-color-scheme: dark)').matches;
const scene = new THREE.Scene();
scene.background = new THREE.Color(dark ? 0x15171c : 0xe9ecf0);
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.localClippingEnabled = true;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.0;
document.getElementById('view').appendChild(renderer.domElement);
const labelR = new CSS2DRenderer();
labelR.domElement.className = 'labels';
document.getElementById('view').appendChild(labelR.domElement);
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;

const camera = new THREE.PerspectiveCamera(38, 1, 0.5, 2000);
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true; controls.maxPolarAngle = Math.PI * 0.62; controls.minDistance = 12; controls.maxDistance = 260;

scene.add(new THREE.HemisphereLight(0xffffff, dark ? 0x30343c : 0x9aa0a8, 0.9));
const key = new THREE.DirectionalLight(0xffffff, 1.2); key.position.set(60, 90, 70); scene.add(key);
const spot = new THREE.SpotLight(0xffc27a, 900, 0, Math.PI / 5, 0.6, 1.6); scene.add(spot, spot.target);

// table
const table = new THREE.Mesh(new THREE.CircleGeometry(70, 64), new THREE.MeshStandardMaterial({ color: dark ? 0x3a3530 : 0xb9a58c, roughness: 0.85 }));
table.rotation.x = -Math.PI / 2; scene.add(table);

// ---------- materials ----------
const clipPlanes = [new THREE.Plane(), new THREE.Plane()];
const M = {
  board: new THREE.MeshStandardMaterial({ color: 0xf3f1ea, roughness: 0.95, side: THREE.DoubleSide }),
  mirror: new THREE.MeshStandardMaterial({ color: 0xffffff, metalness: 1, roughness: 0.04, side: THREE.DoubleSide }),
  foil: new THREE.MeshStandardMaterial({ color: 0xd4d7db, metalness: 1, roughness: 0.38, side: THREE.DoubleSide }),
  black: new THREE.MeshStandardMaterial({ color: 0x0c0c0d, roughness: 0.97, metalness: 0, side: THREE.DoubleSide }),
  cup: new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.05, metalness: 0, transparent: true, opacity: 0.32, clearcoat: 1, side: THREE.DoubleSide, depthWrite: false }),
  water: new THREE.MeshPhysicalMaterial({ color: 0x3b8fe8, roughness: 0.08, transparent: true, opacity: 0.82 }),
  alu: new THREE.MeshStandardMaterial({ color: 0xc9ccd0, metalness: 1, roughness: 0.3, side: THREE.DoubleSide }),
  glass: new THREE.MeshPhysicalMaterial({ color: 0xfff4e0, roughness: 0.05, transparent: true, opacity: 0.35, emissive: 0xffa040, emissiveIntensity: 0.9, side: THREE.DoubleSide }),
  brass: new THREE.MeshStandardMaterial({ color: 0xb59a5a, metalness: 1, roughness: 0.35 }),
  steel: new THREE.MeshStandardMaterial({ color: 0x55595f, metalness: 0.8, roughness: 0.45 }),
  rod: new THREE.MeshStandardMaterial({ color: 0x9da3aa, metalness: 0.9, roughness: 0.3 }),
};
for (const k of ['board', 'mirror', 'foil']) { M[k].clippingPlanes = clipPlanes; M[k].clipIntersection = true; }
const glowMat = new THREE.MeshBasicMaterial({ color: 0xffd08a });

const lathe = (pts, mat, seg = 128, phiStart = 0, phiLen = Math.PI * 2) =>
  new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg, phiStart, phiLen), mat);
const prof = (z0, z1, dr, n = 12) => Array.from({ length: n + 1 }, (_, i) => { const z = z0 + (z1 - z0) * i / n; return [rAt(z) + dr, z]; });

// ---------- device ----------
const device = new THREE.Group(); device.position.y = BASE_T; scene.add(device);
const parts = {};   // name -> {obj, explode: Vector3 offset or scale}
const reg = (name, obj, off, parent = device) => { parent.add(obj); parts[name] = parts[name] || []; parts[name].push({ obj, off: off || new THREE.Vector3(), home: obj.position.clone() }); return obj; };

const BOARD_T = 0.06;
const bandGap = [0, 4, 8];
const seamAngles = [[0.35], [0.85, 1.85], [1.35, 0.35]].map(a => a.map(x => x * Math.PI));
for (let b = 0; b < 3; b++) {
  const [z0] = NODES[b], [z1] = NODES[b + 1];
  const up = new THREE.Vector3(0, bandGap[b], 0);
  reg('film', lathe(prof(z0, z1, 0, 2), M.mirror), up.clone().add(new THREE.Vector3(0, 0, 0)));
  reg('board', lathe(prof(z0, z1, BOARD_T, 2), M.board), up.clone());
  // vertical seams: 2-in (5.08 cm) foil tape on the outside
  for (const a of seamAngles[b]) {
    const rm = rAt((z0 + z1) / 2), w = 5.08 / rm;
    const m = lathe(prof(z0, z1, BOARD_T + 0.05, 2), M.foil, 8, a - w / 2, w);
    const dir = new THREE.Vector3(Math.sin(a), 0, Math.cos(a));
    reg('tape', m, up.clone().add(dir.multiplyScalar(3.5)));
  }
}
// outside joint tape + poster-board hoops at 10 and 20 cm
for (const [j, zj] of [[0, NODES[1][0]], [1, NODES[2][0]]]) {
  const up = new THREE.Vector3(0, (bandGap[j] + bandGap[j + 1]) / 2, 0);
  reg('tape', lathe(prof(zj - 2.54, zj + 2.54, BOARD_T + 0.08, 8), M.foil), up.clone().add(new THREE.Vector3(0, 0, 0)));
  const hoop = new THREE.Group();
  const outer = lathe(prof(zj - 1.25, zj + 1.25, BOARD_T + 0.32, 6), M.board);
  const inner = lathe(prof(zj - 1.25, zj + 1.25, BOARD_T + 0.12, 6), M.board);
  const lo = lathe([[rAt(zj - 1.25) + BOARD_T + 0.12, zj - 1.25], [rAt(zj - 1.25) + BOARD_T + 0.32, zj - 1.25]], M.board);
  const hi = lathe([[rAt(zj + 1.25) + BOARD_T + 0.12, zj + 1.25], [rAt(zj + 1.25) + BOARD_T + 0.32, zj + 1.25]], M.board);
  hoop.add(outer, inner, lo, hi);
  reg('hoop', hoop, up.clone());
}
// rim: foil tape folded over the top edge
{
  const zt = ZTOP, zb = ZTOP - 1.3;
  reg('tape', lathe([[rAt(zb) - 0.03, zb], [rAt(zt) - 0.03, zt + 0.05], [rAt(zt) + BOARD_T + 0.08, zt + 0.05], [rAt(zb) + BOARD_T + 0.08, zb]], M.foil), new THREE.Vector3(0, bandGap[2] + 2, 0));
}
// base disc (in scene, below device floor)
const base = new THREE.Group();
const baseBoard = new THREE.Mesh(new THREE.CylinderGeometry(8.5, 8.5, BASE_T, 64), M.board.clone()); baseBoard.material.clippingPlanes = null; baseBoard.position.y = BASE_T / 2;
const baseFilm = new THREE.Mesh(new THREE.CircleGeometry(8.5, 64), new THREE.MeshStandardMaterial({ color: 0xffffff, metalness: 1, roughness: 0.04 })); baseFilm.rotation.x = -Math.PI / 2; baseFilm.position.y = BASE_T + 0.005;
const pad = new THREE.Mesh(new THREE.CircleGeometry(3.0, 48), M.black); pad.rotation.x = -Math.PI / 2; pad.position.y = BASE_T + 0.012;
base.add(baseBoard, baseFilm, pad);
reg('base', base, new THREE.Vector3(0, -9, 0), scene);

// cup + water + sleeve
const cupG = new THREE.Group();
cupG.add(lathe([[0, 0.02], [CUP_R0, 0.02], [CUP_R1, CUP_H]], M.cup, 64));
{ const e = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.LatheGeometry([new THREE.Vector2(CUP_R0, 0.02), new THREE.Vector2(CUP_R1, CUP_H)], 24), 1), new THREE.LineBasicMaterial({ color: 0xbfd3e0, transparent: true, opacity: 0.55 })); cupG.add(e); }
const rim = new THREE.Mesh(new THREE.TorusGeometry(CUP_R1, 0.1, 8, 64), new THREE.MeshStandardMaterial({ color: 0xeef4f8, roughness: 0.2, transparent: true, opacity: 0.7 })); rim.rotation.x = Math.PI / 2; rim.position.y = CUP_H; cupG.add(rim);
const water = lathe([[0, 0.06], [CUP_R0 - 0.03, 0.06], [cupR(WATER_H) - 0.03, WATER_H], [0, WATER_H]], M.water, 64);
cupG.add(water);
reg('cup', cupG, new THREE.Vector3(0, 40, 0));
const sleeve = lathe([[cupR(0.15) + 0.03, 0.15], [cupR(SLEEVE_H) + 0.03, SLEEVE_H]], M.black, 64);
reg('sleeve', sleeve, new THREE.Vector3(0, 33, 0));

// 30 cm cube outline
const cube = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(30, 30, 30)), new THREE.LineDashedMaterial({ color: dark ? 0x7fd3ff : 0x0b6fb8, dashSize: 1.2, gapSize: 0.8 }));
cube.position.y = 15; cube.computeLineDistances(); cube.visible = false; scene.add(cube);

// ---------- lamp (R40 heat bulb in 8.5" clamp-lamp reflector) ----------
const lamp = new THREE.Group(); scene.add(lamp);
// R40: 12.7 cm face, ~17 cm long. Clear face (glows), silvered cone (internal reflector)
const face = lathe([[0, 0], [3.5, 0.15], [5.6, 0.55], [6.35, 1.2]], M.glass, 64); lamp.add(face);
const cone = lathe([[6.35, 1.2], [6.2, 3.0], [5.0, 6.5], [3.0, 9.5], [1.9, 11.5], [1.7, 12.6]], new THREE.MeshStandardMaterial({ color: 0xe6e8ea, metalness: 1, roughness: 0.12, side: THREE.DoubleSide }), 64); lamp.add(cone);
const filament = new THREE.Mesh(new THREE.CylinderGeometry(0.25, 0.25, 1.6, 12), glowMat); filament.rotation.z = Math.PI / 2; filament.position.y = 4.2; lamp.add(filament);
const screw = new THREE.Mesh(new THREE.CylinderGeometry(1.32, 1.32, 2.4, 24), M.brass); screw.position.y = 13.8; lamp.add(screw);
// clamp-lamp reflector: spun aluminium bowl, 21.6 cm (8.5 in) lip
const bowl = lathe([[10.8, 2.0], [10.4, 5.5], [9.2, 9.5], [7.0, 13.5], [4.2, 16.5], [2.4, 18.0]], M.alu, 72); lamp.add(bowl);
const lip = new THREE.Mesh(new THREE.TorusGeometry(10.8, 0.18, 8, 72), M.alu); lip.rotation.x = Math.PI / 2; lip.position.y = 2.0; lamp.add(lip);
const sock = new THREE.Mesh(new THREE.CylinderGeometry(2.3, 2.4, 5, 24), M.steel); sock.position.y = 20; lamp.add(sock);
const arm = new THREE.Mesh(new THREE.CylinderGeometry(0.6, 0.6, 38, 12), M.rod); arm.rotation.z = Math.PI / 2; arm.position.set(-19, 21.5, 0); lamp.add(arm);
// lamp stand (feet >= 15 cm from bulb centre, per rules)
const stand = new THREE.Group(); scene.add(stand);
const foot = new THREE.Mesh(new THREE.BoxGeometry(14, 1.2, 20), M.steel); foot.position.set(-38, 0.6, 0); stand.add(foot);
const post = new THREE.Mesh(new THREE.CylinderGeometry(0.7, 0.7, 1, 12), M.rod); stand.add(post);
// glow sprite + beam
const glow = new THREE.Mesh(new THREE.CircleGeometry(6.2, 48), new THREE.MeshBasicMaterial({ color: 0xffd9a0, transparent: true, opacity: 0.9 }));
glow.rotation.x = Math.PI / 2; glow.position.y = 0.6; lamp.add(glow);
const beam = new THREE.Mesh(new THREE.CylinderGeometry(6.3, 6.3 + 50 * Math.tan(Math.PI / 6), 50, 48, 1, true), new THREE.MeshBasicMaterial({ color: 0xffb050, transparent: true, opacity: dark ? 0.05 : 0.07, side: THREE.DoubleSide, depthWrite: false }));
scene.add(beam);

function placeLamp() {
  lamp.position.y = H;
  post.scale.y = H + 23; post.position.set(-38, (H + 23) / 2, 0);
  spot.position.set(0, H + 2, 0); spot.target.position.set(0, 0, 0);
  beam.geometry.dispose(); beam.geometry = new THREE.CylinderGeometry(6.3, 6.3 + H * Math.tan(Math.PI / 6), H, 48, 1, true); beam.position.y = H / 2;
}

const dotTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 32; const g = c.getContext('2d'); g.fillStyle = '#fff'; g.beginPath(); g.arc(16, 16, 14, 0, 7); g.fill(); return new THREE.CanvasTexture(c); })();
// ---------- rays (real paths from sim/record_paths_v21.py) ----------
let rayLines, rayHeads, rayTrails, rays = [];
function buildRays() {
  for (const o of [rayLines, rayHeads, rayTrails]) if (o) { scene.remove(o); o.geometry.dispose(); }
  const set = RAYS.heights[String(H)].rays;
  rays = set.map((r, i) => {
    const pts = r.p.map(([x, y, z]) => new THREE.Vector3(x, z + BASE_T, y));
    const cum = [0]; for (let k = 1; k < pts.length; k++) cum.push(cum[k - 1] + pts[k].distanceTo(pts[k - 1]));
    return { cup: r.f === 'c', pts, cum, L: cum[cum.length - 1], ph: (i * 0.6180339) % 1 };
  });
  const pos = [], col = [];
  const cC = new THREE.Color(0xff9a2e), cO = new THREE.Color(dark ? 0x6f7d92 : 0x8a96a8);
  for (const r of rays) for (let k = 0; k < r.pts.length - 1; k++) { const c = r.cup ? cC : cO; pos.push(...r.pts[k].toArray(), ...r.pts[k + 1].toArray()); col.push(c.r, c.g, c.b, c.r, c.g, c.b); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  rayLines = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, opacity: 0.16, depthWrite: false }));
  const tg = new THREE.BufferGeometry(); tg.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(rays.length * 6), 3));
  const tc = []; for (const r of rays) { const c = r.cup ? cC : cO; tc.push(c.r, c.g, c.b, 1, 1, 0.85); }
  tg.setAttribute('color', new THREE.Float32BufferAttribute(tc, 3));
  rayTrails = new THREE.LineSegments(tg, new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, opacity: 0.95 }));
  const hg = new THREE.BufferGeometry(); hg.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(rays.length * 3), 3));
  hg.setAttribute('color', new THREE.Float32BufferAttribute(rays.flatMap(r => r.cup ? [1, 0.75, 0.35] : [0.75, 0.8, 0.9]), 3));
  rayHeads = new THREE.Points(hg, new THREE.PointsMaterial({ size: 1.0, vertexColors: true, sizeAttenuation: true, map: dotTex, alphaTest: 0.4, transparent: true }));
  scene.add(rayLines, rayTrails, rayHeads);
  applyRayVis();
}
const pAt = (r, s, out) => { s = Math.max(0, Math.min(r.L, s)); let k = 1; while (k < r.cum.length - 1 && r.cum[k] < s) k++; const t = (s - r.cum[k - 1]) / ((r.cum[k] - r.cum[k - 1]) || 1); return out.lerpVectors(r.pts[k - 1], r.pts[k], t); };
const tmpA = new THREE.Vector3(), tmpB = new THREE.Vector3();
function animateRays(t) {
  const hp = rayHeads.geometry.attributes.position, tp = rayTrails.geometry.attributes.position;
  rays.forEach((r, i) => {
    const cyc = r.L + 25, s = ((t * 32 + r.ph * cyc) % cyc);
    pAt(r, s, tmpA); pAt(r, s - 5, tmpB);
    if (s > r.L + 4) { tmpA.set(0, -999, 0); tmpB.copy(tmpA); }
    hp.setXYZ(i, tmpA.x, tmpA.y, tmpA.z); tp.setXYZ(2 * i, tmpB.x, tmpB.y, tmpB.z); tp.setXYZ(2 * i + 1, tmpA.x, tmpA.y, tmpA.z);
  });
  hp.needsUpdate = tp.needsUpdate = true;
}

// ---------- labels ----------
const MATS = [
  { n: 1, t: 'Mirror film (inside)', d: 'Self-adhesive PET mirror sheet lines every inside wall and the floor. It bounces light that would miss the cup back toward it.' },
  { n: 2, t: 'Poster board shell', d: 'White poster board, cut flat from printed templates and rolled into 3 cone-shaped bands. Cheap and stiff; no foam (polystyrene is banned).' },
  { n: 3, t: 'Aluminium foil tape', d: 'Joins the seams and band joints on the outside and wraps the top rim so no cut board edge faces the lamp.' },
  { n: 4, t: 'Paper stiffening hoops', d: 'A poster-board ring over each joint keeps the funnel round, so every test run is the same shape. Same shape = predictable result.' },
  { n: 5, t: 'Base disc', d: 'Poster board with mirror film on top. The funnel and the sleeve are fixed to it, so the cup always lands in the same spot.' },
  { n: 6, t: 'Black sleeve', d: 'Thin soda-can aluminium painted flat black, snug around the bottom 4.5 cm of the cup only (overlap untaped, so it springs onto the cup). It soaks up light and passes the heat through the cup wall. It touches the cup, never the water.' },
  { n: 7, t: 'Black pad', d: 'Flat-black spot under the cup so light hitting the floor there turns into heat at the cup bottom.' },
  { n: 8, t: 'Cup + 100 mL water', d: 'Clear 9 oz party cup and water, both handed out by the event supervisor. We put the cup in and lift it straight out.' },
  { n: 9, t: 'Heat lamp (supplied)', d: 'Clamp lamp with a metal reflector and a clear 100–125 W heat bulb, pointing down, 40–55 cm above the table. The supervisor sets the height and time.' },
];
const pins = {};
function pin(n, pos) { const el = document.createElement('div'); el.className = 'pin'; el.innerHTML = `<b>${n}</b><span>${MATS[n - 1].t}</span>`; el.addEventListener('click', () => showMat(n)); const o = new CSS2DObject(el); o.position.copy(pos); pins[n] = o; return o; }
const RX = 0.8, RZ = -0.6;   // screen-right direction for the default camera
device.add(pin(1, new THREE.Vector3(-rAt(20) * 0.75, 20, -rAt(20) * 0.55)));
device.add(pin(2, new THREE.Vector3(rAt(22) * RX + 0.2, 22, rAt(22) * RZ)));
device.add(pin(3, new THREE.Vector3(-rAt(ZTOP) * RX, ZTOP + 0.3, -rAt(ZTOP) * RZ)));
device.add(pin(4, new THREE.Vector3(rAt(10) * RX + 0.5, 10, rAt(10) * RZ)));
base.add(pin(5, new THREE.Vector3(8.5 * RX, BASE_T, 8.5 * RZ + 3)));
sleeve.add(pin(6, new THREE.Vector3(3.1 * RX, 2, 3.1 * RZ + 1.2)));
base.add(pin(7, new THREE.Vector3(-2.9, BASE_T + 0.1, 0.6)));
cupG.add(pin(8, new THREE.Vector3(-3.4, 8, 1.2)));
lamp.add(pin(9, new THREE.Vector3(7, 9, 7)));

// ---------- state / UI ----------
const ui = (id) => document.getElementById(id);
const S = { cut: true, exp: false, rays: true, cube: false, labels: true, min: 0, playing: false, step: 0 };
const STEPS = [
  { t: 'What is this?', b: 'Our entry for the <b>Thermodynamics</b> build event (Science Olympiad, Division C, 2027). A heat lamp shines down on a cup holding 100 mL of water for 10–15 minutes. The device can\'t use power: it just has to <b>steer as much of the lamp\'s heat into the water as possible</b>. Then we <b>predict</b> the final water temperature. The score counts both.', cam: [66, 44, 88], tgt: [0, 27, 0], labels: [9, 1, 2, 6, 8] },
  { t: '1. The lamp shines down', b: 'The supervisor\'s lamp is a clear 125 W heat bulb in a metal clamp reflector, 40–55 cm above the table. Its light spreads out in a wide cone. On its own, a bare cup catches only about <b>1%</b> of it. The rest lands on the table.', cam: [66, 30, 88], tgt: [0, 31, 0], labels: [9, 8] },
  { t: '2. A mirror funnel catches light that would miss', b: 'A round funnel lined with mirror film sits under the lamp. Its curved sides (3 cone bands, a "compound parabolic concentrator") are angled so light coming in at the top bounces down onto the cup. Orange rays reach the cup; grey ones bounce back out. In the simulation, <b>{share}%</b> of the light entering the top reaches the cup.', cam: [38, 44, 52], tgt: [0, 13, 0], labels: [1, 2, 3, 4] },
  { t: '3. Black absorbs it, water heats up', b: 'Mirror film reflects; black absorbs. A flat-black aluminium sleeve around the bottom of the cup, plus a black pad under it, turn the arriving light into heat right at the water. The water itself also soaks up the lamp\'s infrared. Nothing touches the water, as the rules require. Press play to watch it warm.', cam: [15, 15, 21], tgt: [0, 4, 0], labels: [6, 7, 8, 5] },
  { t: '4. Predict the final temperature', b: 'Prediction is worth 20 of the 50 build points. Before the event we run the device at home at every allowed height (40, 45, 50, 55 cm) and time (10–15 min), and print a table of the measured temperature rise. At the event: read the table, add the starting temperature, done. Only paper and a calculator are allowed.', cam: [70, 48, 92], tgt: [0, 22, 0], labels: [8], chart: true },
  { t: '5. Rules check', b: 'Fits inside the 30 cm cube with the cup in it (29.5 cm tall, 29.5 cm wide). No electricity, batteries, or chemical heat. No foam or polystyrene, no banned insulation. Nothing touches the water, and the cup lifts straight out. About $46 of materials.', cam: [58, 42, 74], tgt: [0, 15, 0], labels: [] , cube: true },
];

function setCam(c, tg, instant) {
  const asp = innerWidth / Math.max(1, ui('view').clientHeight);
  const k = asp < 0.8 ? 1.5 : asp < 1.2 ? 1.2 : 1;
  camFrom = { p: camera.position.clone(), t: controls.target.clone() };
  camTo = { p: new THREE.Vector3(...c).multiplyScalar(k), t: new THREE.Vector3(...tg) }; if (asp < 0.8) { camTo.t.y += 4; camTo.p.y += 4; }
  camT = instant ? 1 : 0;
}
let camFrom, camTo, camT = 1;

function updateClip() {
  const az = Math.atan2(camera.position.z - controls.target.z, camera.position.x - controls.target.x), a = THREE.MathUtils.degToRad(48);
  const dir = (th) => new THREE.Vector3(Math.cos(th), 0, Math.sin(th));
  if (S.cut) { clipPlanes[0].set(dir(az - a + Math.PI / 2).negate(), 0); clipPlanes[1].set(dir(az + a - Math.PI / 2).negate(), 0); }
  else { clipPlanes[0].set(new THREE.Vector3(0, 1, 0), 1e4); clipPlanes[1].set(new THREE.Vector3(0, 1, 0), 1e4); }
}
function applyRayVis() { const v = S.rays && !S.exp; for (const o of [rayLines, rayHeads, rayTrails]) if (o) o.visible = v; beam.visible = v; }
function applyLabels() {
  const want = S.labels ? (!S.exp ? STEPS[S.step].labels : [1, 2, 3, 4, 5, 6, 7, 8, 9]) : [];
  for (const n in pins) pins[n].visible = want.includes(+n) && !(S.exp && +n === 9);
}
function setStep(i) {
  S.step = (i + STEPS.length) % STEPS.length; const st = STEPS[S.step];
  const share = Math.round(RAYS.heights[String(H)].cup_share_entering * 100);
  ui('stepTitle').textContent = st.t; ui('stepBody').innerHTML = st.b.replace('{share}', share);
  ui('dots').innerHTML = STEPS.map((_, k) => `<i class="${k === S.step ? 'on' : ''}"></i>`).join('');
  if (st.cube !== undefined || S.cube) { S.cube = !!st.cube; }
  if (S.step === 3 && S.min === 0) { S.playing = true; }
  if (S.exp) toggle('exp', false);
  if (st.chart) ui('chartBox').classList.add('open');
  syncToggles(); setCam(st.cam, st.tgt); applyLabels();
}
function toggle(k, v) { S[k] = v === undefined ? !S[k] : v; if (k === 'exp') { if (S.exp) { S.cut = false; setCam([66, 30, 86], [0, 18, 0]); } lamp.visible = stand.visible = !S.exp; applyLabels(); } if (k === 'labels') applyLabels(); applyRayVis(); syncToggles(); }
function syncToggles() { for (const k of ['cut', 'exp', 'rays', 'cube', 'labels']) ui('t_' + k).classList.toggle('on', S[k]); cube.visible = S.cube; ui('play').textContent = S.playing ? 'Pause' : 'Play'; }
for (const k of ['cut', 'exp', 'rays', 'cube', 'labels']) ui('t_' + k).addEventListener('click', () => toggle(k));
ui('prev').onclick = () => setStep(S.step - 1); ui('next').onclick = () => setStep(S.step + 1);
ui('height').oninput = (e) => { H = +e.target.value; ui('hval').textContent = H; placeLamp(); buildRays(); setStep(S.step); drawChart(); };
ui('time').oninput = (e) => { S.min = +e.target.value; S.playing = false; syncToggles(); };
ui('play').onclick = () => { if (S.min >= 15) S.min = 0; S.playing = !S.playing; syncToggles(); };
ui('chartBtn').onclick = () => ui('chartBox').classList.toggle('open');
ui('matBtn').onclick = () => ui('mats').classList.toggle('open');
ui('matClose').onclick = () => ui('mats').classList.remove('open');
ui('matList').innerHTML = MATS.map(m => `<li id="mat${m.n}"><b>${m.n}</b><div><strong>${m.t}</strong><p>${m.d}</p></div></li>`).join('');
function showMat(n) { ui('mats').classList.add('open'); const el = ui('mat' + n); document.querySelectorAll('#matList li').forEach(x => x.classList.remove('hl')); el.classList.add('hl'); el.scrollIntoView({ block: 'nearest' }); }

const lerpArr = (a, m) => { const i = Math.min(14, Math.floor(m)); return a[i] + (a[i + 1] - a[i]) * (m - i); };
const tempAt = (m, kind = 'funnel') => THERM.T0 + lerpArr(THERM[kind][String(H)], m);
const cold = new THREE.Color(0x3b8fe8), hot = new THREE.Color(0xe2452f);
function updateWater() {
  const T = tempAt(S.min), f = Math.min(1, (T - THERM.T0) / 55);
  M.water.color.copy(cold).lerp(hot, f);
  ui('time').value = S.min;
  const mm = Math.floor(S.min), ss = Math.floor((S.min - mm) * 60);
  ui('tval').textContent = `${mm}:${String(ss).padStart(2, '0')}`;
  ui('temp').textContent = T.toFixed(1) + ' °C';
  ui('bare').textContent = tempAt(S.min, 'bare').toFixed(1) + ' °C';
  const mk = ui('marker'); if (mk) { const [x, y] = cxy(S.min, T); mk.setAttribute('cx', x); mk.setAttribute('cy', y); }
}
const CW = 300, CH = 150, PL = 34, PB = 22;
const cxy = (m, T) => [PL + (CW - PL - 8) * m / 15, CH - PB - (CH - PB - 8) * (T - 20) / 75];
function drawChart() {
  const path = (kind) => Array.from({ length: 31 }, (_, i) => { const m = i / 2; return cxy(m, tempAt(m, kind)).join(','); }).join(' ');
  let g = '';
  for (let T = 20; T <= 95; T += 15) { const [, y] = cxy(0, T); g += `<line x1="${PL}" x2="${CW - 8}" y1="${y}" y2="${y}" class="grid"/><text x="${PL - 4}" y="${y + 3}" text-anchor="end">${T}</text>`; }
  for (let m = 0; m <= 15; m += 5) { const [x] = cxy(m, 20); g += `<text x="${x}" y="${CH - 6}" text-anchor="middle">${m}</text>`; }
  const band = Array.from({ length: 6 }, (_, i) => cxy(10 + i, 20)[0]);
  ui('chart').innerHTML = `<rect x="${band[0]}" y="8" width="${band[5] - band[0]}" height="${CH - PB - 8}" class="band"/>${g}
  <polyline points="${path('funnel')}" class="fun"/><polyline points="${path('bare')}" class="bar"/><circle id="marker" r="4" class="mk"/>
  <text x="${CW - 8}" y="${CH - 6}" text-anchor="end">min</text><text x="${band[0] + 3}" y="18" class="bt">event window</text>`;
  updateWater();
}

// ---------- explode animation ----------
let expT = 0;
function applyExplode(e) {
  for (const k in parts) for (const p of parts[k]) p.obj.position.copy(p.home).addScaledVector(p.off, e);
}

// ---------- loop ----------
function resize() {
  const v = ui('view'); const w = v.clientWidth, h = v.clientHeight;
  renderer.setSize(w, h); labelR.setSize(w, h); camera.aspect = w / h; camera.updateProjectionMatrix();
  document.body.classList.toggle('narrow', w < 700);
}
addEventListener('resize', () => { resize(); setCam(STEPS[S.step].cam, STEPS[S.step].tgt, true); });
controls.addEventListener('start', () => { camT = 1; });

placeLamp(); buildRays(); resize(); drawChart();
camera.position.set(72, 52, 96); controls.target.set(0, 24, 0);
setStep(0); camT = 1; camera.position.copy(camTo.p); controls.target.copy(camTo.t);
const clock = new THREE.Clock(); let last = 0;
renderer.setAnimationLoop(() => {
  const t = clock.getElapsedTime(), dt = Math.min(0.05, t - last); last = t;
  if (camT < 1) { camT = Math.min(1, camT + dt * 1.1); const e = 1 - Math.pow(1 - camT, 3); camera.position.lerpVectors(camFrom.p, camTo.p, e); controls.target.lerpVectors(camFrom.t, camTo.t, e); }
  expT += ((S.exp ? 1 : 0) - expT) * Math.min(1, dt * 4); applyExplode(expT);
  if (S.playing) { S.min = Math.min(15, S.min + dt * 1.0); if (S.min >= 15) { S.playing = false; syncToggles(); } }
  updateWater();
  if (rayHeads && rayHeads.visible) animateRays(t);
  updateClip(); controls.update();
  renderer.render(scene, camera); labelR.render(scene, camera);
});
// URL hash presets, e.g. #step=3&min=10&h=45&exp=1
{ const q = new URLSearchParams(location.hash.slice(1));
  if (q.has('h')) { H = +q.get('h'); ui('height').value = H; ui('hval').textContent = H; placeLamp(); buildRays(); drawChart(); }
  if (q.has('step')) { setStep(+q.get('step')); camT = 1; camera.position.copy(camTo.p); controls.target.copy(camTo.t); }
  if (q.has('min')) { S.min = +q.get('min'); S.playing = false; syncToggles(); }
  if (q.get('exp') === '1') { toggle('exp', true); camT = 1; camera.position.copy(camTo.p); controls.target.copy(camTo.t); expT = 1; }
  if (q.get('cut') === '0') toggle('cut', false);
  if (q.get('mats') === '1') ui('mats').classList.add('open');
  if (q.get('chart') === '1') ui('chartBox').classList.add('open');
}
window.__ready = true;
