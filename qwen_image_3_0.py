"""Qwen Image 3.0 via the WaveSpeed Python SDK. Set WAVESPEED_API_KEY before running."""

from typing import Any, Dict, List, Optional
import wavespeed

__version__ = "0.1.0"
MODELS = {
    "text_to_image": "alibaba/qwen-image-3.0/text-to-image",
    "edit": "alibaba/qwen-image-3.0/edit",
    "pro_text_to_image": "alibaba/qwen-image-3.0-pro/text-to-image",
    "pro_edit": "alibaba/qwen-image-3.0-pro/edit",
}
__all__ = ["MODELS", "upload", "text_to_image", "edit", "pro_text_to_image", "pro_edit"]


def upload(file: Any) -> str:
    """Return a URL for a local file path or binary file object."""
    return wavespeed.upload(file)


def _run(
    name: str, params: Dict[str, Any], timeout: Optional[float], poll_interval: float
) -> List[str]:
    payload = {k: v for k, v in params.items() if v is not None}
    result = wavespeed.run(
        MODELS[name], payload, timeout=timeout, poll_interval=poll_interval
    )
    return list(result["outputs"])


def text_to_image(
    prompt: str,
    *,
    aspect_ratio: Optional[str] = None,
    enable_prompt_expansion: Optional[bool] = None,
    resolution: Optional[str] = None,
    seed: Optional[int] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Run alibaba/qwen-image-3.0/text-to-image and return output URLs.

    Args:
        prompt: Text prompt describing the desired image, supports Chinese and English (max 800 characters)
        aspect_ratio: The aspect ratio of the generated image. Defaults to 1:1. Choices: 1:1, 1:2, 2:1, 1:3, 3:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 9:21, 21:9.
        enable_prompt_expansion: Whether to enable intelligent prompt expansion
        resolution: Output resolution tier. All tiers are billed at the same price. Choices: 1k, 2k.
        seed: Random seed for reproducibility (-1 for random, 0-2147483647 for specific seed)
        timeout: Maximum wait in seconds.
        poll_interval: Seconds between status checks.
    """
    return _run(
        "text_to_image",
        {
            "prompt": prompt,
            "aspect_ratio": aspect_ratio,
            "enable_prompt_expansion": enable_prompt_expansion,
            "resolution": resolution,
            "seed": seed,
        },
        timeout,
        poll_interval,
    )


def edit(
    prompt: str,
    images: List[str],
    *,
    aspect_ratio: Optional[str] = None,
    enable_prompt_expansion: Optional[bool] = None,
    resolution: Optional[str] = None,
    seed: Optional[int] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Run alibaba/qwen-image-3.0/edit and return output URLs.

    Args:
        prompt: Text prompt describing the desired edit, supports Chinese and English (max 800 characters)
        images: Reference images for editing (1-3 images, 384-2048px each dimension)
        aspect_ratio: The aspect ratio of the generated image. If not specified, it is determined automatically from the input image. Choices: 1:1, 1:2, 2:1, 1:3, 3:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 9:21, 21:9.
        enable_prompt_expansion: Whether to enable intelligent prompt expansion
        resolution: Output resolution tier used for billing. Choices: 1k, 2k.
        seed: Random seed for reproducibility (-1 for random, 0-2147483647 for specific seed)
        timeout: Maximum wait in seconds.
        poll_interval: Seconds between status checks.
    """
    return _run(
        "edit",
        {
            "prompt": prompt,
            "images": images,
            "aspect_ratio": aspect_ratio,
            "enable_prompt_expansion": enable_prompt_expansion,
            "resolution": resolution,
            "seed": seed,
        },
        timeout,
        poll_interval,
    )


def pro_text_to_image(
    prompt: str,
    *,
    aspect_ratio: Optional[str] = None,
    enable_prompt_expansion: Optional[bool] = None,
    resolution: Optional[str] = None,
    seed: Optional[int] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Run alibaba/qwen-image-3.0-pro/text-to-image and return output URLs.

    Args:
        prompt: Text prompt describing the desired image, supports Chinese and English (max 800 characters)
        aspect_ratio: The aspect ratio of the generated image. Defaults to 1:1. Choices: 1:1, 1:2, 2:1, 1:3, 3:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 9:21, 21:9.
        enable_prompt_expansion: Whether to enable intelligent prompt expansion
        resolution: Output resolution tier used for billing. Choices: 1k, 2k.
        seed: Random seed for reproducibility (-1 for random, 0-2147483647 for specific seed)
        timeout: Maximum wait in seconds.
        poll_interval: Seconds between status checks.
    """
    return _run(
        "pro_text_to_image",
        {
            "prompt": prompt,
            "aspect_ratio": aspect_ratio,
            "enable_prompt_expansion": enable_prompt_expansion,
            "resolution": resolution,
            "seed": seed,
        },
        timeout,
        poll_interval,
    )


def pro_edit(
    prompt: str,
    images: List[str],
    *,
    aspect_ratio: Optional[str] = None,
    enable_prompt_expansion: Optional[bool] = None,
    resolution: Optional[str] = None,
    seed: Optional[int] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Run alibaba/qwen-image-3.0-pro/edit and return output URLs.

    Args:
        prompt: Text prompt describing the desired edit, supports Chinese and English (max 800 characters)
        images: Reference images for editing (1-3 images, 384-2048px each dimension)
        aspect_ratio: The aspect ratio of the generated image. If not specified, it is determined automatically from the input image. Choices: 1:1, 1:2, 2:1, 1:3, 3:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 9:21, 21:9.
        enable_prompt_expansion: Whether to enable intelligent prompt expansion
        resolution: Output resolution tier used for billing. Choices: 1k, 2k.
        seed: Random seed for reproducibility (-1 for random, 0-2147483647 for specific seed)
        timeout: Maximum wait in seconds.
        poll_interval: Seconds between status checks.
    """
    return _run(
        "pro_edit",
        {
            "prompt": prompt,
            "images": images,
            "aspect_ratio": aspect_ratio,
            "enable_prompt_expansion": enable_prompt_expansion,
            "resolution": resolution,
            "seed": seed,
        },
        timeout,
        poll_interval,
    )
