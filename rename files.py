import os

def rename_files_in_folder(folder_path, prefix):
    files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
    files.sort()
    for idx, filename in enumerate(files, start=1):
        ext = os.path.splitext(filename)[1]
        new_name = f"{prefix}{idx}{ext}"
        src = os.path.join(folder_path, filename)
        dst = os.path.join(folder_path, new_name)
        os.rename(src, dst)
        print(f"Renamed: {filename} -> {new_name}")

# Example usage:
folder = r"C:\Users\Devas\Desktop\album covers"
rename_files_in_folder(folder, "AlbumArt_Devas_")