# Engineering Workbench — portable CAD, DAQ and Forge examples

**Status:** alpha, static/data-only, offline. This is a working JSON artifact editor and relationship preview, **not** a native KiCad schematic/PCB editor, code executor, CAM controller, manufacturing approval or a live connection to the Forge.

## What ships

The self-contained `engineering/index.html` includes:

1. **Eight-channel precision DAQ:** ESP32-S3 ↔ ADS131M08 signal path, supply and sensor input nodes, evidence relationships; no unconditioned analog inputs.
2. **CAD / Forge / Frog:** KiCad source, derived CAD index, Forgejo/Akka checks, Frog task and WeftMark/Nostoi evidence relationships.
3. **CNC plasma fixture:** CAD, drawing, CAM, guarded machine and dimensional inspection process; no G-code execution.

Choose a preset, edit bounded JSON (up to 64 KiB), validate, inspect the node/link graph and export the edited artifact to a local `.json` file. Import local JSON explicitly using the file chooser. Nothing is sent to any server. User-supplied values are rendered as text, not executable scripts or HTML. The in-file CSP denies network connections, forms and external resources. No browser storage is required.

The editor implements its own narrow `ragbaz.vbaz.engineering-example/1` **proposed** example format. It is not a replacement for `ragbaz-common`'s mature artifact contracts, not a Replicad execution format and not a KiCad native file. Exported JSON cannot be treated as engineering verification.

## Usage

### From the source repository (no installation or server)

Open `engineering/index.html` in a browser. It works without a network or additional JavaScript packages.

### From a v-BAZ offline bundle

`tools/build-offline-bundle.sh` now copies the page into `offline/engineering/index.html`; you can open it on the machine used to prepare the bundle before any v-BAZ installation.

### From a v-BAZ Windows/Alpine installation

The Windows installer stages the static page under the v-BAZ subdirectory on the EFI System Partition (accounted for in its space check). On the first Alpine provisioning boot, the page is copied to `/opt/vbaz/engineering/index.html` and the transient ESP copy is deleted. This location is **on the Alpine host**, not automatically exposed via Rebekah gateway or LAN. Use a local graphical browser or transfer the file to a browser-equipped client; do not turn on a public HTTP server to expose it.

The page can also be opened on Windows directly from the repository before installing v-BAZ. Installation remains potentially destructive and should only be tested in a virtual machine first.

## Validate

```sh
python3 test/test-engineering.py
sh test/check-wiring.sh
```

The Python checks need Node for a JavaScript syntax check; no browser test, Windows installer integration test or first-boot VM qualification has yet run.

## Next milestones

- Consume `ragbaz-common`'s versioned EDA/CAD artifact projections instead of duplicating them in the standalone viewer.
- Add an optional local-only **KiCad source editor integration** through a separately scoped engineering service; never evaluate user-authored scripts in the privileged v-BAZ host.
- Add a Forge workflow observation view with explicit availability, revision identity and untrusted data handling; do not assume public APIs or expose credentials.
- Add a Frog task board driven by model-authoritative status, not authored statuses in example JSON.
- Add native downloads of SVG/PDF example drawings only through a validated drafting backend.
- Exercise packaging in a v-BAZ VM, document copied-file hashes, and test offline browser execution and accessibility.

## Linked engineering plans

- [CAD/Forge/DAQ implementation](https://github.com/tabenius/cad/blob/main/docs/CAD-FORGE-DAQ-HANDOFF.md)
- [Frog execution tasks](https://github.com/tabenius/frog/blob/main/docs/CAD-FORGE-TASK-HANDOFF.md)
- [Precision DAQ hardware specification](https://github.com/tabenius/ragbaz-futures/blob/main/plans/engineering-design-index/HANDOFF-ADS131M08-ESP32S3-EDA-v0.1.md)
- [RAGBAZ shared geometry/Replicad architecture](https://github.com/tabenius/ragbaz-common/blob/main/docs/REPLICAD-ARCHITECTURE.md)
