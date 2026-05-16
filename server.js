/**
 * Dev launcher: starts the Flask app so you can use `npm run dev`
 * (Flask remains the web server; Node only orchestrates the process.)
 */
const { spawn } = require("child_process");

const root = __dirname;
const python = process.env.PYTHON || "python";
const child = spawn(python, ["app.py"], {
  cwd: root,
  stdio: "inherit",
  shell: process.platform === "win32",
});

child.on("exit", (code) => process.exit(code ?? 0));
