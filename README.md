# Qwen3-VL Attention Visualizer

Visualize attention patterns of **Qwen3-VL** vision-language models. This tool extracts and displays attention scores from both the vision encoder and language model, showing which image regions the model focuses on when generating each token.

---

## Requirements

Install the required packages:

```bash
pip install torch transformers qwen-vl-utils matplotlib
```

## Usage

See `demo.ipynb` for complete visualization examples.

## Notes

- **Import order matters**: Always import `qwen3_vl_patch` before `transformers` to enable vision encoder attention extraction
- **Use eager attention**: Set `attn_implementation="eager"` when loading the model. Flash Attention and SDPA may not return attention weights
- **Single image only**: Currently supports visualization for single images only. Video inputs are not supported

## Acknowledgements

- [VLM-Visualizer](https://github.com/zjysteven/VLM-Visualizer) - Original visualization tools for LLaVA
- [qwenvl-attention-visualizer](https://github.com/likaixin2000/qwenvl-attention-visualizer) - Visualization tools for Qwen2[.5]-VL
- [Qwen3-VL](https://github.com/QwenLM/Qwen3-VL) - The Qwen3-VL model by Qwen Team
