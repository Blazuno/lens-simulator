# Builds models/metric_int8.onnx (CPU fallback) from the fp32 export.
from onnxruntime.quantization import quantize_dynamic, QuantType
quantize_dynamic("metric_fp32.onnx", "metric_int8.onnx", weight_type=QuantType.QUInt8)
