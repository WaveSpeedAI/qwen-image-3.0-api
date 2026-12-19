import qwen_image_3_0 as api

outputs = api.pro_text_to_image(
    prompt="A two-color woodcut poster of a mountain tram. Print only the title “山行” in two large white characters."
)
for output in outputs:
    print(output)
