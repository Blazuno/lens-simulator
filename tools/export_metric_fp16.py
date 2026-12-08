import torch, onnx
from torch import nn
from transformers import AutoModelForDepthEstimation
m = AutoModelForDepthEstimation.from_pretrained("hf").eval().half()
class W(nn.Module):
    def __init__(s, m): super().__init__(); s.m = m
    def forward(s, pixel_values):
        m = s.m; pv = pixel_values.half()
        hs = m.backbone.forward_with_filtered_kwargs(pv).feature_maps
        H, W_ = pv.shape[2], pv.shape[3]
        hs = m.neck(hs, H // 14, W_ // 14)
        h = m.head
        x = h.conv1(hs[h.head_in_index])
        x = nn.functional.interpolate(x, size=(H, W_), mode="bilinear", align_corners=True)
        x = h.activation2(h.conv3(h.activation1(h.conv2(x)))) * h.max_depth
        return x.squeeze(1).float()
with torch.no_grad():
    torch.onnx.export(W(m), (torch.randn(1, 3, 252, 336),), "metric_fp16.onnx", input_names=["pixel_values"], output_names=["predicted_depth"],
        dynamic_axes={"pixel_values": {2: "h", 3: "w"}, "predicted_depth": {1: "h", 2: "w"}}, opset_version=17, dynamo=False)


