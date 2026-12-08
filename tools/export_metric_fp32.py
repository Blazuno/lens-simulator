import torch, numpy as np, onnxruntime as ort
from torch import nn
from transformers import AutoModelForDepthEstimation
m = AutoModelForDepthEstimation.from_pretrained("hf").eval()
print("type:", m.config.depth_estimation_type, "max_depth:", m.config.max_depth)
class W(nn.Module):
    def __init__(s, m): super().__init__(); s.m = m
    def forward(s, pixel_values):
        m = s.m
        hs = m.backbone.forward_with_filtered_kwargs(pixel_values).feature_maps
        H, W_ = pixel_values.shape[2], pixel_values.shape[3]
        ph, pw = H // 14, W_ // 14
        hs = m.neck(hs, ph, pw)
        h = m.head
        x = h.conv1(hs[h.head_in_index])
        x = nn.functional.interpolate(x, size=(H, W_), mode="bilinear", align_corners=True)
        x = h.activation2(h.conv3(h.activation1(h.conv2(x)))) * h.max_depth
        return x.squeeze(1)
w = W(m)
with torch.no_grad():
    x = torch.randn(1, 3, 196, 266)
    print("wrapper matches model:", float((w(x) - m(pixel_values=x).predicted_depth).abs().max()))
    torch.onnx.export(w, (torch.randn(1, 3, 252, 336),), "metric_fp32.onnx", input_names=["pixel_values"], output_names=["predicted_depth"],
        dynamic_axes={"pixel_values": {2: "h", 3: "w"}, "predicted_depth": {1: "h", 2: "w"}}, opset_version=17, dynamo=False)
s = ort.InferenceSession("metric_fp32.onnx")
for shp in [(1,3,196,266),(1,3,364,280),(1,3,280,210)]:
    x = torch.randn(*shp)
    with torch.no_grad(): ref = m(pixel_values=x).predicted_depth.numpy()
    out = s.run(None, {"pixel_values": x.numpy()})[0]
    print(shp, "->", out.shape, "max abs diff", float(np.abs(out-ref).max()))
