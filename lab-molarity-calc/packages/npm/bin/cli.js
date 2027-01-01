#!/usr/bin/env node
import { calcMolarity, calcDilution, analyzeSequence } from "../src/index.js";
const args = process.argv.slice(2);
const cmd = args[0];
const getArg = (flag) => { const i = args.indexOf(flag); return i >= 0 ? args[i + 1] : undefined; };
try {
  if (cmd === "molarity") console.log(JSON.stringify(calcMolarity(Number(getArg("--mass")), Number(getArg("--volume")), Number(getArg("--mw"))), null, 2));
  else if (cmd === "dilution") console.log(JSON.stringify(calcDilution(Number(getArg("--c1")), Number(getArg("--c2")), Number(getArg("--v2"))), null, 2));
  else if (cmd === "sequence") console.log(JSON.stringify(analyzeSequence(getArg("--seq")), null, 2));
  else console.log("Usage: lab-molarity-calc <molarity|dilution|sequence> [options]\nFor laboratory research use only. Not medical advice.");
} catch (err) { console.error(err.message); process.exit(1); }
