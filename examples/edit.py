import argparse
import qwen_image_3_0 as api

parser = argparse.ArgumentParser()
parser.add_argument("images", nargs="+", help="Public images URL(s)")
args = parser.parse_args()
outputs = api.edit(
    prompt="Change the wall color to turquoise. Keep the lettering, furniture and shadows unchanged.",
    images=args.images,
)
for output in outputs:
    print(output)
