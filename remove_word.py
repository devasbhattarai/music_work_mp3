# List of words/phrases to remove (add more as needed)
import os
import re

REMOVE_WORDS = [
    r"\(Official Music Video\)",
    r"OfficialMusicVideo",
    r"\(Official Video\)",
    r"OfficialVideo",
    r"\(Lyrics\)",
    r"\[Lyrics\]",
    r"Official Music Video",
    r"Youtube",
    r"Lyrics",
    r"HD",
    r"4K",
    r"MV",
    r"vevo",
    r"Officialaudio",
    r"\(Official4kVideo\)",  # Fixed: escaped parentheses
    r"\(\)",                 # Fixed: escaped parentheses
    r"upgrade",
    r"\[\]"                  # Fixed: escaped brackets
]

def clean_filename(filename):
    name, ext = os.path.splitext(filename)
    for word in REMOVE_WORDS:
        name = re.sub(word, '', name, flags=re.IGNORECASE)
    # Remove extra spaces and underscores
    name = re.sub(r'[_\(\)]+', ' ', name).strip()
    return f"{name}{ext}"

def remove_words_from_filenames(folder_path):
    for filename in os.listdir(folder_path):
        old_path = os.path.join(folder_path, filename)
        if os.path.isfile(old_path):
            new_filename = clean_filename(filename)
            new_path = os.path.join(folder_path, new_filename)
            if old_path != new_path:
                os.rename(old_path, new_path)

# Example usage:
remove_words_from_filenames(r'C:\Users\Devas\Desktop\batch 2')