# static-html

Stack: plain HTML + CSS, zero dependencies, no `package.json`.

FrostDeploy SHOULD detect: `kind: static`, no build step, serve the repo root as-is via Caddy `file_server`.

Note: there is deliberately no `package.json` here, so auto-detect's fallback (`framework: static`, default `buildCmd: "npm run build"`) would fail with no build script to run. The included `frostdeploy.json` (`build.command: null`, `output: "."`, `install: "none"`) is what makes this deployable — it mirrors example 4 in `docs/FROSTDEPLOY-JSON.md` and is the intended way to ship a bare HTML site.
