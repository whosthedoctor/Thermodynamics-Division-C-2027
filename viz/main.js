import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { CSS2DRenderer, CSS2DObject } from 'three/examples/jsm/renderers/CSS2DRenderer.js';
import DATA from './rays.json';

// Sim coords: cm, z up. Three: y up. map (x, y, z) -> (x, z, y).
const SP = 42; // spacing between designs
const ORDER = [
  { key: 'square5', name: 'v1: 5-panel square funnel', abs: [19.9, 16.7, 9.8], col: 0x9aa4b2 },
  { key: 'parab', name: 'Paraboloid', abs: [24.7, 22.1, 16.5], col: 0x9aa4b2 },
  { key: 'cone', name: 'Straight round cone', abs: [29.6, 23.8, 16.5], col: 0x9aa4b2 },
  { key: 'cpc3', name: 'PICK: 3-band faceted CPC', abs: [42.2, 36.7, 21.5], col: 0xffd27a },
];
const HW = 3.69, CUP_R0 = 2.75, CUP_R1 = 3.75, CUP_H = 10;

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x15171c);
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.setSize(window.innerWidth, window.innerHeight);
document.body.appendChild(renderer.domElement);
const labelR = new CSS2DRenderer();
labelR.setSize(window.innerWidth, window.innerHeight);
Object.assign(labelR.domElement.style, { position: 'absolute', top: '0', pointerEvents: 'none' });
document.body.appendChild(labelR.domElement);

const camera = new THREE.PerspectiveCamera(40, window.innerWidth / window.innerHeight, 1, 2000);
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
const midX = SP * 1.5;
function viewAll() {
  const portrait = window.innerWidth < window.innerHeight;
  const wide = window.innerWidth > 900;
  const ox = wide ? 38 : 0;
  camera.position.set(midX + ox, portrait ? 120 : 75, portrait ? 600 : 215);
  controls.target.set(midX + ox, portrait ? 30 : 22, 0);
}
viewAll();

scene.add(new THREE.HemisphereLight(0xffffff, 0x333344, 1.6));
const dl = new THREE.DirectionalLight(0xffffff, 1.4); dl.position.set(60, 120, 90); scene.add(dl);

// table
const table = new THREE.Mesh(new THREE.BoxGeometry(SP * 4 + 30, 1, 70), new THREE.MeshStandardMaterial({ color: 0x3a3227, roughness: 0.9 }));
table.position.set(midX, -0.5, 0); scene.add(table);

function label(text, cls, pos, parent) {
  const el = document.createElement('div'); el.className = cls; el.innerHTML = text;
  const o = new CSS2DObject(el); o.position.copy(pos); (parent || scene).add(o); return o;
}

const mirror = new THREE.MeshStandardMaterial({ color: 0xc9d3de, metalness: 0.9, roughness: 0.25, side: THREE.DoubleSide, transparent: true, opacity: 0.45, depthWrite: false });
const mirrorPick = mirror.clone(); mirrorPick.color = new THREE.Color(0xffe6a8);

function cupGroup() {
  const g = new THREE.Group();
  const cup = new THREE.Mesh(new THREE.CylinderGeometry(CUP_R1, CUP_R0, CUP_H, 40, 1, true),
    new THREE.MeshStandardMaterial({ color: 0xffffff, transparent: true, opacity: 0.25, side: THREE.DoubleSide, depthWrite: false }));
  cup.position.y = CUP_H / 2; g.add(cup);
  const rw = CUP_R0 + (CUP_R1 - CUP_R0) * HW / CUP_H;
  const water = new THREE.Mesh(new THREE.CylinderGeometry(rw, CUP_R0, HW, 40), new THREE.MeshStandardMaterial({ color: 0x3d8bff, transparent: true, opacity: 0.85 }));
  water.position.y = HW / 2; g.add(water);
  const sleeveTop = 4.2, rs = CUP_R0 + (CUP_R1 - CUP_R0) * sleeveTop / CUP_H;
  const sleeve = new THREE.Mesh(new THREE.CylinderGeometry(rs + 0.08, CUP_R0 + 0.08, sleeveTop, 40, 1, true), new THREE.MeshStandardMaterial({ color: 0x111111, roughness: 0.8, side: THREE.DoubleSide }));
  sleeve.position.y = sleeveTop / 2; g.add(sleeve);
  return g;
}

function lathe(nodes, mat, open) { // nodes: [z, r]
  const pts = nodes.map(([z, r]) => new THREE.Vector2(r, z));
  return new THREE.Mesh(new THREE.LatheGeometry(pts, 72, open ? Math.PI * 0.5 : 0, open ? Math.PI * 1.5 : Math.PI * 2), mat);
}

function squareFunnel(nodes, mat) { // nodes [z, half-width]
  const pos = [];
  for (let s = 0; s < nodes.length - 1; s++) {
    const [z0, w0] = nodes[s], [z1, w1] = nodes[s + 1];
    const corners = [[1, 1], [-1, 1], [-1, -1], [1, -1]];
    for (let k = 0; k < 4; k++) {
      const a = corners[k], b = corners[(k + 1) % 4];
      const A0 = [a[0] * w0, z0, a[1] * w0], B0 = [b[0] * w0, z0, b[1] * w0];
      const A1 = [a[0] * w1, z1, a[1] * w1], B1 = [b[0] * w1, z1, b[1] * w1];
      pos.push(...A0, ...B0, ...B1, ...A0, ...B1, ...A1);
    }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.computeVertexNormals();
  return new THREE.Mesh(g, mat);
}

const rayGroups = { cup: [], out: [], lost: [] };
const RAYCOL = { cup: 0x3cff8a, out: 0xff5a5a, lost: 0x777777 };
const stats = {};

ORDER.forEach((d, i) => {
  const g = new THREE.Group(); g.position.x = i * SP; scene.add(g);
  const pick = d.key === 'cpc3';
  const prof = DATA.profiles[d.key];
  const mat = pick ? mirrorPick : mirror;
  if (d.key === 'square5') g.add(squareFunnel(prof, mat));
  else {
    let nodes = prof.map(([z, r]) => [z, r]);
    if (nodes[0][0] > 0.01) nodes = [[0, 8], ...nodes]; // vertical well wall
    g.add(lathe(nodes, mat));
    const edge = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.LatheGeometry(nodes.map(([z, r]) => new THREE.Vector2(r, z)), 12)), new THREE.LineBasicMaterial({ color: pick ? 0xffd27a : 0x8a96a6, transparent: true, opacity: 0.35 }));
    g.add(edge);
  }
  if (d.key === 'square5') {
    const e = new THREE.LineSegments(new THREE.EdgesGeometry(g.children[0].geometry, 1), new THREE.LineBasicMaterial({ color: 0x8a96a6, transparent: true, opacity: 0.5 }));
    g.add(e);
  }
  // floor disc / square
  const floor = new THREE.Mesh(d.key === 'square5' ? new THREE.PlaneGeometry(8.4, 8.4) : new THREE.CircleGeometry(8, 48), new THREE.MeshStandardMaterial({ color: 0xb8c2cc, metalness: 0.8, roughness: 0.3 }));
  floor.rotation.x = -Math.PI / 2; floor.position.y = (d.key === 'square5' ? 0.6 : 0) + 0.02; g.add(floor);
  const cg = cupGroup(); cg.position.y = d.key === 'square5' ? 0.6 : 0; g.add(cg);
  // lamp
  const bulb = new THREE.Mesh(new THREE.SphereGeometry(6.3, 24, 16), new THREE.MeshBasicMaterial({ color: 0xffb347 }));
  bulb.position.y = DATA.Hb + 6.3; g.add(bulb);
  const refl = new THREE.Mesh(new THREE.CylinderGeometry(4, 10.8, 9, 32, 1, true), new THREE.MeshStandardMaterial({ color: 0x999999, metalness: 0.9, roughness: 0.3, side: THREE.DoubleSide }));
  refl.position.y = DATA.Hb + 9; g.add(refl);
  // rays
  const st = { cup: 0, out: 0, lost: 0, bounce: 0 };
  const buckets = { cup: [], out: [], lost: [] };
  DATA.designs[d.key].forEach((r, ri) => {
    st[r.f]++;
    if (r.f === 'cup') st.bounce += r.p.length - 3;
    if (ri >= 110) return;
    for (let k = 0; k < r.p.length - 1; k++) {
      const a = r.p[k], b = r.p[k + 1];
      buckets[r.f].push(a[0], a[2], a[1], b[0], b[2], b[1]);
    }
  });
  for (const f of Object.keys(buckets)) {
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(buckets[f], 3));
    const ln = new THREE.LineSegments(geo, new THREE.LineBasicMaterial({ color: RAYCOL[f], transparent: true, opacity: f === 'cup' ? 0.6 : 0.45 }));
    g.add(ln); rayGroups[f].push(ln);
  }
  const n = DATA.designs[d.key].length;
  stats[d.key] = st;
  label(`<b>${d.name}</b><br><span class="big">${d.abs[1]}%</span> absorbed<br><span class="sub">${Math.round(100 * st.cup / n)}% of rays reach cup<br>${Math.round(100 * st.out / n)}% bounce out</span>`,
    pick ? 'lbl pick' : 'lbl', new THREE.Vector3(0, -6, 22), g);
});

// chart
const chart = document.getElementById('chart');
const H = [40, 50, 65];
const rows = [{ name: 'Bare cup', abs: [1.8, 1.2, 0.7] }, ...ORDER];
chart.innerHTML = `<div class="ch">Share of lamp's downward output absorbed by the water (sim, R = 0.88)</div>` + rows.map(r =>
  `<div class="row${r.key === 'cpc3' ? ' pk' : ''}"><div class="nm">${r.name.replace('PICK: ', '')}</div>` +
  H.map((h, j) => `<div class="bw"><div class="bar" style="width:${(r.abs[j] / 45 * 100).toFixed(1)}%"></div><span>${r.abs[j]}%</span></div>`).join('') + '</div>').join('') +
  `<div class="axis"><div class="nm"></div>${H.map(h => `<div class="bw">bulb ${h} cm</div>`).join('')}</div>`;

// buttons
const vis = { cup: true, out: true, lost: true };
function setVis() { for (const f in rayGroups) rayGroups[f].forEach(l => l.visible = vis[f]); }
document.querySelectorAll('[data-f]').forEach(b => b.onclick = () => { const f = b.dataset.f; vis[f] = !vis[f]; b.classList.toggle('off', !vis[f]); setVis(); });
let cur = 3;
function frame(i) { cur = (i + 4) % 4; const portrait = window.innerWidth < window.innerHeight;
  camera.position.set(cur * SP + 25, 55, portrait ? 130 : 80); controls.target.set(cur * SP, portrait ? 22 : 15, 0); }
document.getElementById('pickview').onclick = () => frame(3);
document.getElementById('prev').onclick = () => frame(cur - 1);
document.getElementById('next').onclick = () => frame(cur + 1);
document.getElementById('allview').onclick = () => { viewAll(); };
document.getElementById('toggleui').onclick = () => document.getElementById('why').classList.toggle('hide');
if (window.innerWidth < 700) document.getElementById('chart').classList.add('hide');
document.getElementById('togglechart').onclick = () => document.getElementById('chart').classList.toggle('hide');
if (window.innerWidth < window.innerHeight) frame(3);
window.__view = (k) => { if (k === 'pick') document.getElementById('pickview').onclick(); else viewAll(); };

window.addEventListener('resize', () => {
  camera.aspect = window.innerWidth / window.innerHeight; camera.updateProjectionMatrix();
  renderer.setSize(window.innerWidth, window.innerHeight); labelR.setSize(window.innerWidth, window.innerHeight);
});
(function loop() { requestAnimationFrame(loop); controls.update(); renderer.render(scene, camera); labelR.render(scene, camera); })();
