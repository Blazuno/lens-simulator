# Models

Depth Anything V2 **Metric Indoor Small** ([depth-anything/Depth-Anything-V2-Metric-Indoor-Small-hf](https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Indoor-Small-hf), Apache-2.0),
exported to ONNX for this project. Both files take `pixel_values` (float32, 1×3×H×W, H and W multiples of 14,
ImageNet-normalised) and return `predicted_depth` (float32, 1×H×W) in **metres** (0–20 m).

| File | Size | Used for | Mean error vs fp32* |
|---|---|---|---|
| `metric_fp16.onnx` | 50 MB | WebGPU with fp16 | 0.1 cm (0.0%) |
| `metric_int8.onnx` | 27 MB | CPU (WASM) fallback | 5.8 cm (2.9%) |

\* COCO sample photo at 336×252. A 4-bit q4f16 build was tried and rejected: 9.6% error, biased short.

## Rebuilding

Download `config.json`, `preprocessor_config.json` and `model.safetensors` from the model page into a folder
called `hf`, then (needs `torch transformers onnx onnxruntime`):

    python tools/export_metric_fp32.py   # metric_fp32.onnx, checked against PyTorch at 3 sizes
    python tools/export_metric_fp16.py   # metric_fp16.onnx, exported in half precision from PyTorch
    python tools/quantize_int8.py        # metric_int8.onnx

The scripts wrap the model so the output size follows the input: the stock Transformers head converts
the size to a Python int, which freezes it at export time.
