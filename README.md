# Qwen Image 3.0 API

Python functions for text-to-image and editing with standard and Pro models on [WaveSpeedAI](https://wavespeed.ai/qwen-image-3-api?utm_source=github&utm_medium=readme&utm_campaign=qwen-image-3.0-api). Each function uses the [official SDK](https://github.com/WaveSpeedAI/wavespeed-python) and returns all output URLs.

[API key](https://wavespeed.ai/accesskey) · [Workflow guide](https://github.com/WaveSpeedAI/awesome-qwen-image-api) · [Playground and pricing](https://wavespeed.ai/qwen-image-3-api?utm_source=github&utm_medium=readme&utm_campaign=qwen-image-3.0-api)

## Quick start

```bash
python -m pip install "git+https://github.com/WaveSpeedAI/qwen-image-3.0-api.git"
export WAVESPEED_API_KEY="your-key"
```

Calls use your WaveSpeed balance. For local files use `api.upload(path)` to obtain a URL.

```python
import qwen_image_3_0 as api

outputs = api.text_to_image(
    prompt='A two-color woodcut poster of a mountain tram. Print only the title “山行” in two large white characters.',
    timeout=600,
)
for output in outputs:
    print(output)
```

## Inputs and outputs

For editing use one to three input images, each 384–2048 pixels per dimension. Write the requested change in English or Chinese and name the parts to preserve.

| Python function | Model and pricing | Example |
|---|---|---|
| `text_to_image` | [alibaba/qwen-image-3.0/text-to-image](https://wavespeed.ai/models/alibaba/qwen-image-3.0/text-to-image?utm_source=github&utm_medium=readme&utm_campaign=qwen-image-3.0-api) | [Python](examples/text_to_image.py) |
| `edit` | [alibaba/qwen-image-3.0/edit](https://wavespeed.ai/models/alibaba/qwen-image-3.0/edit?utm_source=github&utm_medium=readme&utm_campaign=qwen-image-3.0-api) | [Python](examples/edit.py) |
| `pro_text_to_image` | [alibaba/qwen-image-3.0-pro/text-to-image](https://wavespeed.ai/models/alibaba/qwen-image-3.0-pro/text-to-image?utm_source=github&utm_medium=readme&utm_campaign=qwen-image-3.0-api) | [Python](examples/pro_text_to_image.py) |
| `pro_edit` | [alibaba/qwen-image-3.0-pro/edit](https://wavespeed.ai/models/alibaba/qwen-image-3.0-pro/edit?utm_source=github&utm_medium=readme&utm_campaign=qwen-image-3.0-api) | [Python](examples/pro_edit.py) |

Media examples take public URLs as positional arguments. Run a media example with `--help` to check their order. Optional arguments set to `None` use server defaults. Timeouts and polling intervals are in seconds. A timeout stops local waiting and may leave a running job.

## Development

Run `python -m pip install -e .` from the checkout, then `python -m unittest discover -s tests`. Tests use no credits.

[MIT](LICENSE)
