# lens-simulator

A mobile web app that uses the phone camera to simulate eyeglass lens types:
single vision, bifocal, trifocal, progressive and more.

## Pages

- **`vision.html`: uncorrected vision simulator.** Enter a prescription (sphere, cylinder, axis) and age.
  The live camera view is blurred per pixel the way that eye would see it, using the metric depth model
  below. Split view compares uncorrected with corrected; tap to measure distance and blur.
- **`index.html`: depth test.** Benchmarks the depth model on the phone and shows distances.

### How the vision simulation works

For each pixel: focus demand `D = 1 / distance` (dioptres). The eye's far-point vergence per meridian is
`−sphere` (axis meridian) and `−(sphere + cylinder)` (perpendicular); accommodation `0…amp` (Hofstetter
average `18.5 − 0.3 × age`) is chosen to best focus that pixel. Residual error per meridian, less a 0.15 D
depth of focus, times pupil diameter gives the blur angle, which becomes an **elliptical disc**
blur rotated by the axis (astigmatism), gathered in linear light in a WebGL2 shader.
Axis uses the standard TABO convention as seen by the wearer.

### Lens types

"With glasses" applies a lens design on top of the distance prescription: single vision (distance or
reading), flat-top 28 and executive bifocals, a 7×28 trifocal, standard and wide progressives, and an office
progressive. Each screen pixel is a gaze direction, so it maps to a point on the lens (1 mm of lens ≈ 1/25 rad,
i.e. 12 mm vertex + 13 mm to the eye's centre of rotation). The design gives the extra power at that point as
a power vector; progressives also carry Minkwitz-style unwanted astigmatism on the lower sides (oblique axes).
Prescription and lens astigmatism combine as power vectors (M, J0, J45). Zones with extra power magnify about
their optical centre, which produces the bifocal image jump and the progressive's distortion. The models are
illustrative approximations, not any manufacturer's design.

At 1× the camera's ~50–67° field is shrunk onto a screen that covers ~11° of your view, so blur looks
smaller than in life; **True scale** zooms to match (assumes 0.165 mm per CSS pixel and a chosen viewing
distance).

## Depth test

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
