# lens-simulator

A mobile web app that uses the phone camera to simulate eyeglass lens types:
single vision, bifocal, trifocal, progressive and more.

## Current stage: depth test

`index.html` is a feasibility test. It runs
[Depth Anything V2 Metric Indoor Small](https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Indoor-Small-hf)
(exported to ONNX in `models/`, see `models/README.md`) on the live camera and shows distance in metres.
Tap the depth map to measure any point. The original relative-depth model is still selectable for comparison.
It runs, entirely in the browser
([ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html),
WebGPU with a CPU/WASM fallback), and reports inference speed. If phones can produce
depth fast enough (about 8 frames a second), the simulator can blur by real distance
instead of only by phone tilt.

- Nothing is uploaded: camera frames stay on the device.
- The runtime loads from jsDelivr. The metric model (50 MB fp16 for WebGPU, 27 MB int8 for CPU) is served from this repo; the relative model comes from Hugging Face.
- Camera access needs HTTPS, which GitHub Pages provides.

## Run it

Live: https://blazuno.github.io/lens-simulator/ (once GitHub Pages is enabled:
Settings → Pages → Deploy from a branch → `main`, `/ (root)`).

Locally: serve the folder with any static server, for example
`npx serve .`, and open it on `localhost` (camera works on localhost without HTTPS).
