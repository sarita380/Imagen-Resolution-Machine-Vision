import os
from PIL import Image
#import cv2
import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
# =========================
# Helper functions
# =========================

def ensure_output_dir(folder):
    if not os.path.exists(folder):
        os.makedirs(folder)

def is_grayscale(img):
    return img.mode == 'L'

def is_color(img):
    return img.mode == 'RGB'

# =========================
# Sampling
# Down-sample by factor, then up-sample back
# =========================

def downsample_image(img, factor):
    width, height = img.size
    new_width = width // factor
    new_height = height // factor

    if img.mode == 'RGB':
        out = Image.new('RGB', (new_width, new_height))
    else:
        out = Image.new('L', (new_width, new_height))

    in_pixels = img.load()
    out_pixels = out.load()

    for y in range(new_height):
        for x in range(new_width):
            src_x = x * factor
            src_y = y * factor
            out_pixels[x, y] = in_pixels[src_x, src_y]

    return out

def upsample_nearest(img, target_width, target_height):
    src_width, src_height = img.size

    if img.mode == 'RGB':
        out = Image.new('RGB', (target_width, target_height))
    else:
        out = Image.new('L', (target_width, target_height))

    in_pixels = img.load()
    out_pixels = out.load()

    for y in range(target_height):
        for x in range(target_width):
            src_x = x * src_width // target_width
            src_y = y * src_height // target_height
            out_pixels[x, y] = in_pixels[src_x, src_y]

    return out

# =========================
# Grayscale quantization
# 256 -> levels
# =========================

def quantize_grayscale(img, levels):
    if img.mode != 'L':
        raise ValueError("Grayscale quantization requires an 8-bit grayscale image (mode 'L').")

    width, height = img.size
    out = Image.new('L', (width, height))

    in_pixels = img.load()
    out_pixels = out.load()

    step = 256 // levels

    for y in range(height):
        for x in range(width):
            old_val = in_pixels[x, y]
            new_val = (old_val // step) * step

            if new_val > 255:
                new_val = 255

            out_pixels[x, y] = new_val

    return out

# =========================
# Color quantization
# 24-bit RGB -> 2^6 colors or 2^3 colors
# =========================

def quantize_color(img, total_colors):
    if img.mode != 'RGB':
        raise ValueError("Color quantization requires an RGB color image.")

    width, height = img.size
    out = Image.new('RGB', (width, height))

    in_pixels = img.load()
    out_pixels = out.load()

    # 2^6 = 64 colors -> 4 levels/channel because 4^3 = 64
    # 2^3 = 8 colors -> 2 levels/channel because 2^3 = 8
    if total_colors == 64:
        channel_levels = 4
    elif total_colors == 8:
        channel_levels = 2
    else:
        raise ValueError("Supported values are only 64 and 8 colors.")

    step = 256 // channel_levels

    for y in range(height):
        for x in range(width):
            r, g, b = in_pixels[x, y]

            rq = (r // step) * step
            gq = (g // step) * step
            bq = (b // step) * step

            if rq > 255:
                rq = 255
            if gq > 255:
                gq = 255
            if bq > 255:
                bq = 255

            out_pixels[x, y] = (rq, gq, bq)

    return out

# =========================
# Main
# =========================

def main():
    # Change these file names as needed
    grayscale_image_path = "rose1.jpg"      # rose image for grayscale
    color_image_path = "LogoSaraAliaga.jpg"       #  RGB image for color quantization

    output_folder = "project1_outputs"
    ensure_output_dir(output_folder)

    # -------------------------
    # Load grayscale image
    # -------------------------
    gray_img = Image.open(grayscale_image_path)

    # Convert to grayscale only if needed
    if gray_img.mode != 'L':
        gray_img = gray_img.convert('L')

    original_width, original_height = gray_img.size
    print("Grayscale image size:", original_width, "x", original_height)

    # Save original grayscale
    gray_img.save(os.path.join(output_folder, "original_grayscale.png"))

    # -------------------------
    # 1. Sampling
    # -------------------------
    sampling_factors = [2, 4, 8, 16, 32]

    for factor in sampling_factors:
        down = downsample_image(gray_img, factor)
        up = upsample_nearest(down, original_width, original_height)

        down_name = f"downsample_factor_{factor}.png"
        up_name = f"upsample_back_factor_{factor}.png"

        down.save(os.path.join(output_folder, down_name))
        up.save(os.path.join(output_folder, up_name))

        print(f"Saved sampling results for factor {factor}")

    # -------------------------
    # 2. Grayscale Quantization
    # -------------------------
    gray_levels_list = [128, 64, 32, 16, 8, 4, 2]

    for levels in gray_levels_list:
        quantized = quantize_grayscale(gray_img, levels)
        file_name = f"grayscale_quantized_{levels}_levels.png"
        quantized.save(os.path.join(output_folder, file_name))
        print(f"Saved grayscale quantized image with {levels} levels")

    # -------------------------
    # 3. Color Quantization
    # -------------------------
    if os.path.exists(color_image_path):
        color_img = Image.open(color_image_path)

        if color_img.mode != 'RGB':
            color_img = color_img.convert('RGB')

        color_img.save(os.path.join(output_folder, "original_color.png"))

        for colors in [64, 8]:
            color_quantized = quantize_color(color_img, colors)
            file_name = f"color_quantized_{colors}_colors.png"
            color_quantized.save(os.path.join(output_folder, file_name))
            print(f"Saved color quantized image with {colors} colors")
    else:
        print("\nNo color image found for part 3.")
        print("Add an RGB image named 'color_input.jpg' in the same folder to run color quantization.")

    print("\nProject 1 processing completed successfully.")

if __name__ == "__main__":
    main()



output_folder = "project1_outputs"

file_order = [
    "original_grayscale.png",
    "upsample_back_factor_2.png",
    "upsample_back_factor_4.png",
    "upsample_back_factor_8.png",
    "upsample_back_factor_16.png",
    "upsample_back_factor_32.png",
    "grayscale_quantized_128_levels.png",
    "grayscale_quantized_64_levels.png",
    "grayscale_quantized_32_levels.png",
    "grayscale_quantized_16_levels.png",
    "grayscale_quantized_8_levels.png",
    "grayscale_quantized_4_levels.png",
    "grayscale_quantized_2_levels.png",
    "original_color.png",
    "color_quantized_64_colors.png",
    "color_quantized_8_colors.png",
]

existing_files = [f for f in file_order if os.path.exists(os.path.join(output_folder, f))]

cols = 4
rows = (len(existing_files) + cols - 1) // cols

plt.figure(figsize=(16, 4 * rows))

for i, filename in enumerate(existing_files, 1):
    file_path = os.path.join(output_folder, filename)
    img = Image.open(file_path)

    plt.subplot(rows, cols, i)
    if img.mode == "L":
        plt.imshow(img, cmap="gray")
    else:
        plt.imshow(img)

    plt.title(filename.replace("_", " ").replace(".png", ""), fontsize=9)
    plt.axis("off")

plt.tight_layout()
#plt.show()