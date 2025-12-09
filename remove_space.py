# import os

# desktop_path = r"C:\Users\Devas\Desktop\test_audo"

# for filename in os.listdir(desktop_path):
#     if filename.lower().endswith(".mp3"):
#         name, ext = os.path.splitext(filename)
#         new_name = name.replace(" ", "").capitalize() + ext
#         old_file = os.path.join(desktop_path, filename)
#         new_file = os.path.join(desktop_path, new_name)
#         if old_file != new_file:
#             os.rename(old_file, new_file)
#this capatilize after dash and parenthesis also


import os
import re

def smart_capitalize(s):
    # Capitalize each word, including inside parentheses and after dashes
    def cap(match):
        return match.group(0).capitalize()
    # Capitalize after dash or at start
    s = re.sub(r'(^|-|\()[a-z]', lambda m: m.group(0).upper(), s)
    # Lowercase everything else
    s = re.sub(r'(?<!^|-|\()[A-Z]', lambda m: m.group(0).lower(), s)
    return s

desktop_path = r"C:\Users\Devas\Desktop\batch 2"

for filename in os.listdir(desktop_path):
    if filename.lower().endswith(".mp3"):
        name, ext = os.path.splitext(filename)
        # Remove spaces, split by dash and parentheses, capitalize each part
        parts = re.split(r'(-|\(|\))', name)
        new_parts = []
        for part in parts:
            if part in "-()":
                new_parts.append(part)
            else:
                # Capitalize each word in the part
                new_parts.append(''.join(word.capitalize() for word in part.split()))
        new_name = ''.join(new_parts) + ext
        old_file = os.path.join(desktop_path, filename)
        new_file = os.path.join(desktop_path, new_name)
        if old_file != new_file:
            os.rename(old_file, new_file)