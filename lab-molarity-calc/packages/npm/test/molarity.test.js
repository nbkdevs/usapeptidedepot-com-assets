import test from "node:test";
import assert from "node:assert/strict";
import { calcMolarity, calcDilution, analyzeSequence } from "../src/index.js";

test("calcMolarity computes 5 mM", () => {
  const r = calcMolarity(10, 2, 1000);
  assert.equal(r.concentration.mgPerMl, 5);
  assert.equal(r.mm, 5);
});
test("calcDilution computes C1V1=C2V2", () => {
  const r = calcDilution(10, 2, 500);
  assert.equal(r.stockVolume, 100);
  assert.equal(r.diluentVolume, 400);
});
test("analyzeSequence computes GHK", () => {
  const r = analyzeSequence("GHK");
  assert.equal(r.length, 3);
  assert.ok(r.molecularWeightDa > 339 && r.molecularWeightDa < 342);
});
