# Design files

| File | Board |
| --- | --- |
| `desktop.dc.html` | Desktop: patient list, Patient Chart lightbox, video and report lightboxes |
| `mobile.dc.html` | Mobile: patient cards and full-screen Patient Chart |

These are the design canvas's source files. They render only inside the canvas. Opened straight in a browser they won't display the design, so use them to look up markup, copy and values, not as a preview.

**To see and click through the design**, open the canvas: [Nelva Patient Table Redesign](https://claude.ai/artifact/LiwgxbW8gctB1XyT9d5btz). Press Play on the Desktop or Mobile board, then click rows, milestones, column headers and buttons.

**To click through it outside Claude**, use the prototype: https://llambrano.github.io/nelva-virtual-coach/. The `desktop.html` and `mobile.html` pages at the repo root are generated from these files by `prototype/build.py`, using a small renderer in `prototype/runtime.js`. After changing a design file here, run `python3 prototype/build.py` and commit the result.

**All patient data in these files is made up**: 15 fictional patients, with "today" set to 11/13/2026. None of it is real patient information.

The build checklist and open questions are in the [README](../README.md) at the repo root.
