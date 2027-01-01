import assert from "node:assert/strict";
import { evaluateLog } from "./core.js";
const r = evaluateLog("refrigerated_stock", [{ tempC: 4.5, hours: 10 }, { tempC: 11, hours: 3 }]);
assert.equal(r.status, "WATCH");
assert.equal(r.excursionCount, 1);
assert.equal(r.estRemainingDays, 24);
console.log("coldchain-vial-tracker docker core test passed");
