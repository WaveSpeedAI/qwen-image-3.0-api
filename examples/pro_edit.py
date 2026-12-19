import argparse
import qwen_image_3_0 as api

parser = argparse.ArgumentParser()
parser.add_argument("images", nargs="+", help="Public images URL(s)")
args = parser.parse_args()
outputs = api.pro_edit(
    prompt="Replace the sky with a pale sunset and preserve the roofline.",
    images=args.images,
)
for output in outputs:
    print(output)
