/** Roles shared with the product Vianova DS. Cross-file aliasing needs Organization/Enterprise
 *  and this team is on Professional, so these are restated in the artefact primitive tier.
 *  This test is what makes the restatement safe.
 *
 *  Independence holds: capture/ds-reference.json is a committed constant with provenance —
 *  no fetch, no package dependency, no submodule. */
import { test } from "node:test";
import assert from "node:assert/strict";
import { readCapture, readDsReference, colorEntries } from "../scripts/lib/capture.ts";

const capture = readCapture();
const ds = readDsReference();
const lookup = new Map(colorEntries(capture).map(([c, n, e]) => [`${c}|${n}`, e]));

test("the shared-role contract is non-empty", () => {
  assert.ok(Object.keys(ds.sharedRoles).length > 0, "no shared roles declared — the guard would be vacuous");
});

test("every declared shared role exists in the capture", () => {
  for (const key of Object.keys(ds.sharedRoles)) {
    assert.ok(lookup.has(key), `ds-reference declares ${key}, which is not in the Figma capture`);
  }
});

test("every shared role still matches the Vianova DS value", () => {
  for (const [key, dsRole] of Object.entries(ds.sharedRoles)) {
    const dsValue = ds.roles[dsRole];
    assert.ok(dsValue, `${key} maps to DS role "${dsRole}", which is not recorded in ds-reference.json`);
    assert.equal(
      String(lookup.get(key)!.value).toLowerCase(),
      dsValue!.value.toLowerCase(),
      `${key} is ${lookup.get(key)!.value} but Vianova DS \`${dsRole}\` is ${dsValue!.value}. ` +
        `Either the artefact library drifted, or the DS changed and ds-reference.json must be updated in the same PR.`,
    );
  }
});

test("the retired teal appears nowhere", () => {
  for (const [coll, name, e] of colorEntries(capture)) {
    assert.notEqual(
      String(e.value).toLowerCase(), "#14b7a5",
      `${coll}/${name} uses #14b7a5, retired company-wide on 2026-09-29`,
    );
  }
});

test("no marketing purple or magenta leaks into a page-body role", () => {
  // The gradients legitimately contain these; nothing else may.
  const banned = new Set(["#ba00c7", "#fc0061", "#6000f3"]);
  for (const [coll, name, e] of colorEntries(capture)) {
    if (coll === "Artefact / Gradient" || coll === "Artefact / Primitive") continue;
    // 2026-10-13: tertiary/default deliberately takes the gradient's first stop. It is
    // display-only at 3.95:1 and contrast.test.ts pins that marking, so the guard that
    // matters — no gradient colour as a *body* role — is still enforced, not waived.
    if (e.use === "display") continue;
    assert.ok(
      !banned.has(String(e.value).toLowerCase()),
      `${coll}|${name} uses ${e.value} — gradient-only colour used as a page or data role`,
    );
  }
});

// ---- Brand colours, paper hues and gradients: Vianova DS foundations is canonical (ruled 2026-11-24).

const gradients = Object.entries(ds.brand.gradients).filter(([k]) => !k.startsWith("$"));

test("every DS brand colour is in the capture, under its DS name, at the DS value", () => {
  for (const [name, c] of Object.entries(ds.brand.colours)) {
    const e = lookup.get(c.capture);
    assert.ok(e, `DS --brand-${name} has no capture entry at ${c.capture}`);
    assert.ok(c.capture.endsWith(`/${name}`), `${c.capture} is not named after the DS colour "${name}"`);
    assert.equal(String(e.value).toLowerCase(), c.value, `${c.capture} is ${e.value} but Vianova DS ${c.cssVar} is ${c.value}`);
  }
});

test("every paper hue and its tint match the DS foundations page", () => {
  for (const [role, h] of Object.entries(ds.brand.paperHues)) {
    for (const [key, want] of [[h.capture, h.value], [h.tintCapture, h.tint]] as const) {
      const e = lookup.get(key);
      assert.ok(e, `DS paper hue ${h.name} (${role}) has no capture entry at ${key}`);
      assert.equal(String(e.value).toLowerCase(), want, `${key} is ${e.value} but the DS page lists ${h.name} as ${want}`);
    }
  }
});

test("every DS gradient is in the capture, stop for stop, evenly spaced", () => {
  for (const [name, g] of gradients) {
    const [coll, prefix] = g.capturePrefix.split("|");
    const stops = colorEntries(capture).filter(([c, n]) => c === coll && n.startsWith(prefix!));
    assert.deepEqual(
      stops.map(([, , e]) => String(e.value).toLowerCase()), g.stops,
      `gradient/${name} in the capture does not match the DS stops ${g.stops.join(" → ")}`,
    );
    const step = 100 / (g.stops.length - 1);
    stops.forEach(([, n, e], i) =>
      assert.equal(e.stop, Math.round(i * step), `${coll}|${n} sits at ${e.stop}%, the DS draws it at ${Math.round(i * step)}%`));
  }
});

test("every gradient stop aliases a DS brand colour or the documented hot end", () => {
  const allowed = new Set([...Object.values(ds.brand.colours).map((c) => c.capture.split("|")[1]), "gradient-hot/end"]);
  for (const [coll, n, e] of colorEntries(capture)) {
    if (coll !== "Artefact / Gradient") continue;
    assert.ok(e.aliasOf && allowed.has(e.aliasOf.name), `${coll}|${n} aliases ${e.aliasOf?.name ?? "nothing"}, not a brand colour`);
  }
});
