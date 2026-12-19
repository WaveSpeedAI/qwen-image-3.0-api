import unittest
from unittest.mock import patch
import qwen_image_3_0 as api

CASES = [
    (
        "text_to_image",
        "alibaba/qwen-image-3.0/text-to-image",
        {
            "prompt": "A two-color woodcut poster of a mountain tram. Print only the title “山行” in two large white characters."
        },
    ),
    (
        "edit",
        "alibaba/qwen-image-3.0/edit",
        {
            "prompt": "Change the wall color to turquoise. Keep the lettering, furniture and shadows unchanged.",
            "images": ["https://example.org/photo.jpg"],
        },
    ),
    (
        "pro_text_to_image",
        "alibaba/qwen-image-3.0-pro/text-to-image",
        {
            "prompt": "A two-color woodcut poster of a mountain tram. Print only the title “山行” in two large white characters."
        },
    ),
    (
        "pro_edit",
        "alibaba/qwen-image-3.0-pro/edit",
        {
            "prompt": "Replace the sky with a pale sunset and preserve the roofline.",
            "images": ["https://example.org/photo.jpg"],
        },
    ),
]


class WrapperTests(unittest.TestCase):
    def test_routes_and_defaults(self):
        self.assertEqual(set(api.MODELS), {name for name, _, _ in CASES})
        for name, model, inputs in CASES:
            with (
                self.subTest(name=name),
                patch.object(
                    api.wavespeed,
                    "run",
                    autospec=True,
                    return_value={"outputs": ["one", "two"]},
                ) as run,
            ):
                self.assertEqual(
                    getattr(api, name)(**inputs, timeout=60, poll_interval=2),
                    ["one", "two"],
                )
                run.assert_called_once_with(model, inputs, timeout=60, poll_interval=2)

    def test_option(self):
        with patch.object(
            api.wavespeed, "run", autospec=True, return_value={"outputs": []}
        ) as run:
            api.text_to_image(**CASES[0][2], enable_prompt_expansion=False)
            self.assertEqual(
                run.call_args.args[1], dict(CASES[0][2], enable_prompt_expansion=False)
            )

    def test_timeout(self):
        with patch.object(api.wavespeed, "run", side_effect=TimeoutError):
            with self.assertRaises(TimeoutError):
                api.text_to_image(**CASES[0][2])
