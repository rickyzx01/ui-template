/* lens.js — edge refraction for floating glass buttons (Liquid Glass style).
   Applies to .btn / .btn-icon / .tab / .chip inside a .float container (not .btn-fill, not disabled, not .is-on).
   Toward the rim, what is behind gets stretched outward; the center stays as is.
   Content never folds back and always moves the same way as the scroll.
   Works only in Chromium browsers (Chrome / Edge). Elsewhere the CSS fallback (blur only) is used. */
(() => {
  const ok = !!(navigator.userAgentData && navigator.userAgentData.brands.some(b => /Chrom/.test(b.brand)));
  if (!ok) return;

  const BLUR = 1.5;                         // px, blur applied together with the refraction
  const RIM = { bez: 0.7, smin: 0.12, q: 2 }; // rim width (x radius), stretch at the very edge, falloff
  const SEL = ".float :is(.btn, .btn-icon, .tab, .chip):not(.btn-fill):not(:disabled):not(.is-disabled):not(.is-on)";
  const NS = "http://www.w3.org/2000/svg";

  const svg = document.createElementNS(NS, "svg");
  svg.setAttribute("width", 0); svg.setAttribute("height", 0); svg.setAttribute("aria-hidden", "true");
  svg.style.position = "absolute";
  const defs = document.createElementNS(NS, "defs");
  svg.append(defs);

  const cache = new Map(), ids = new WeakMap(); let n = 0;

  function map(w, h, dpr) {
    const key = w + "x" + h + "@" + dpr;
    if (cache.has(key)) return cache.get(key);
    const r = Math.min(w, h) / 2, bez = r * RIM.bez, A = (1 - RIM.smin) * bez / (RIM.q + 1);
    const W = Math.round(w * dpr), H = Math.round(h * dpr);
    const c = document.createElement("canvas"); c.width = W; c.height = H;
    const ctx = c.getContext("2d"), im = ctx.createImageData(W, H);
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
      const px = (i + .5) / dpr - w / 2, py = (j + .5) / dpr - h / 2;
      const qx = Math.abs(px) - (w / 2 - r), qy = Math.abs(py) - (h / 2 - r);
      let d, nx, ny;
      if (qx > 0 && qy > 0) { const L = Math.hypot(qx, qy) || 1; d = r - L; nx = Math.sign(px) * qx / L; ny = Math.sign(py) * qy / L; }
      else if (qx > qy) { d = r - qx; nx = Math.sign(px); ny = 0; }
      else { d = r - qy; nx = 0; ny = Math.sign(py); }
      const m = d >= 0 && d < bez ? Math.pow(1 - d / bez, RIM.q + 1) : 0;
      const o = (j * W + i) * 4;
      im.data[o] = 128 - nx * m * 127; im.data[o + 1] = 128 - ny * m * 127; im.data[o + 2] = 128; im.data[o + 3] = 255;
    }
    ctx.putImageData(im, 0, 0);
    const v = { url: c.toDataURL(), scale: 2 * A };
    cache.set(key, v); return v;
  }

  function set(el, attrs) { for (const k in attrs) el.setAttribute(k, attrs[k]); return el; }

  function apply(el) {
    const w = Math.round(el.offsetWidth), h = Math.round(el.offsetHeight);
    if (!w || !h) return;
    if (!ids.has(el)) ids.set(el, "ut-lens-" + (++n));
    const id = ids.get(el), m = map(w, h, Math.min(devicePixelRatio || 1, 2));
    let f = defs.querySelector("#" + id);
    if (f) f.remove();
    f = set(document.createElementNS(NS, "filter"), { id, x: 0, y: 0, width: w, height: h, filterUnits: "userSpaceOnUse", primitiveUnits: "userSpaceOnUse", "color-interpolation-filters": "sRGB" });
    f.append(
      set(document.createElementNS(NS, "feImage"), { href: m.url, x: 0, y: 0, width: w, height: h, result: "m", preserveAspectRatio: "none" }),
      set(document.createElementNS(NS, "feDisplacementMap"), { in: "SourceGraphic", in2: "m", scale: m.scale, xChannelSelector: "R", yChannelSelector: "G" })
    );
    defs.append(f);
    el.style.backdropFilter = `url(#${id}) blur(${BLUR}px)`;
    el.dataset.lens = "";
  }

  const ro = new ResizeObserver(es => es.forEach(e => apply(e.target)));
  let queued = false;
  function scan() {
    queued = false;
    document.querySelectorAll("[data-lens]").forEach(el => {
      if (!el.matches(SEL)) { el.style.backdropFilter = ""; delete el.dataset.lens; ro.unobserve(el); }
    });
    document.querySelectorAll(SEL).forEach(el => { if (!("lens" in el.dataset)) { apply(el); ro.observe(el); } });
  }
  const queue = () => { if (!queued) { queued = true; requestAnimationFrame(scan); } };

  function start() {
    document.body.append(svg);
    scan();
    new MutationObserver(queue).observe(document.body, { subtree: true, childList: true, attributes: true, attributeFilter: ["class", "disabled"] });
    addEventListener("resize", () => cache.clear());
  }
  document.readyState === "loading" ? document.addEventListener("DOMContentLoaded", start) : start();
})();
