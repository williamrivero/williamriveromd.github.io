# iPad visual regression check (run each round)

`NODE_PATH=<playwright> node tools/locator/regression/reg.js <preview-url> <round> [previous-round]`

WebKit, touch, iPad 1180x820 and 820x1180, Light and Dark, with a full rotation cycle and the details panel open and closed.
Screenshots, a report.json and a pixel comparison with the previous round are written to ~/Downloads/Dialysis Locator/preview/regression/<round>/.
Hard assertions: search box at least 80% of its column, no cut-off chips/count note/selects, legend not over the map center, map at least 50% of the viewport in portrait, never both drawers open in portrait. Exit code 1 on any failure. Baseline: round r7b (failures reproduced the real iPad findings).
