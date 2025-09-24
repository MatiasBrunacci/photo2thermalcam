"""
Thermal Camera Photo Converter
Author: Matias Brunacci
License: Creative Commons Attribution 4.0 International (CC BY 4.0)
https://creativecommons.org/licenses/by/4.0/

You are free to use, modify, and distribute this code, 
as long as proper credit is given to the author.
"""


from PIL import Image
import os

TARGET_W, TARGET_H = 2048, 1152
BACKGROUND = (255, 255, 255)  # White. Change to (0,0,0) if you prefer black.

def resize_with_padding(img):
    # Rotate if portrait to better fit landscape target
    if img.height > img.width:
        img = img.rotate(90, expand=True)

    w, h = img.size
    # Scale (upscale allowed) to fit inside target
    scale = min(TARGET_W / w, TARGET_H / h)
    new_w = max(1, int(round(w * scale)))
    new_h = max(1, int(round(h * scale)))
    img = img.resize((new_w, new_h), Image.LANCZOS)

    # Create final canvas with background
    background = Image.new("RGB", (TARGET_W, TARGET_H), BACKGROUND)
    off_x = (TARGET_W - new_w) // 2
    off_y = (TARGET_H - new_h) // 2
    background.paste(img, (off_x, off_y))
    return background

def convert_for_camera(input_path, output_path):
    img = Image.open(input_path).convert("RGB")
    final_img = resize_with_padding(img)
    final_img.save(output_path, format="JPEG", quality=95, optimize=True)

def batch_convert():
    base_folder = os.path.dirname(os.path.abspath(__file__))
    input_folder = os.path.join(base_folder, "originals")
    output_folder = base_folder  # root (D:\PHOTO)

    if not os.path.exists(input_folder):
        print("⚠ Input folder 'originals' not found.")
        return

    # reset numbering each run
    counter = 0
    for filename in sorted(os.listdir(input_folder)):
        lower = filename.lower()
        if lower.endswith((".jpg", ".jpeg", ".png", ".bmp")):
            input_path = os.path.join(input_folder, filename)
            new_name = f"PHO{counter:05d}.JPG"
            output_path = os.path.join(output_folder, new_name)
            try:
                convert_for_camera(input_path, output_path)
                print(f"✔ {filename} -> {new_name}")
                counter += 1
            except Exception as e:
                print(f"✘ Error with {filename} -> {e}")

    print("✅ Done. Files are ready in:", output_folder)

if __name__ == "__main__":
    batch_convert()
