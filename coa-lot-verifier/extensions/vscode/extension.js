const vscode = require("vscode");
function validateCas(cas) {
  const parts = String(cas || "").trim().split("-");
  if (parts.length !== 3) return false;
  const [p1, p2, p3] = parts;
  if (p1.length < 2 || p1.length > 7 || p2.length !== 2 || p3.length !== 1) return false;
  const digits = p1 + p2;
  if (!/^\d+$/.test(digits) || !/^\d$/.test(p3)) return false;
  let sum = 0;
  for (let i = 0; i < digits.length; i++) sum += (digits.length - i) * Number(digits[i]);
  return sum % 10 === Number(p3);
}
function activate(context) {
  context.subscriptions.push(
    vscode.commands.registerCommand("coaLotVerifier.validateCas", async () => {
      const cas = await vscode.window.showInputBox({ prompt: "Enter CAS Registry Number (e.g., 7732-18-5)" });
      if (!cas) return;
      vscode.window.showInformationMessage("CAS " + cas + ": " + (validateCas(cas) ? "Valid check digit" : "Invalid check digit"));
    }),
    vscode.commands.registerCommand("coaLotVerifier.calcMsPpm", async () => {
      const theo = Number(await vscode.window.showInputBox({ prompt: "Theoretical MW (Da)" }));
      const obs = Number(await vscode.window.showInputBox({ prompt: "Observed MS MW (Da)" }));
      if (!(theo > 0) || !(obs > 0)) return;
      const delta = (obs - theo).toFixed(4);
      const ppm = (((obs - theo) / theo) * 1e6).toFixed(2);
      vscode.window.showInformationMessage("MS Delta: " + delta + " Da (" + ppm + " ppm)");
    })
  );
}
function deactivate() {}
module.exports = { activate, deactivate };
