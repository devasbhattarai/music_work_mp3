from PIL import Image
import os

input_folder = r"C:\Users\Devas\Desktop\Meera list"
output_folder = r"C:\Users\Devas\Desktop"


os.makedirs(output_folder, exist_ok=True)

# Compression quality (1 = worst, 95 = best)
quality = 60  

# Loop 
for filename in os.listdir(input_folder):
    if filename.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
        img_path = os.path.join(input_folder, filename)
        img = Image.open(img_path)

        # Convert PNGs to RGB 
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")

        # Save compressed image
        output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".jpg")
        img.save(output_path, "JPEG", optimize=True, quality=quality)

        print(f"Compressed: {filename} → {output_path}")
