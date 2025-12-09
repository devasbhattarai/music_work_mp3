import os
import random
import time  # New import for os.utime
from mutagen.id3 import ID3, APIC, error
from mutagen.mp3 import MP3

# Folders
mp3_folder = r"C:\Users\Devas\Desktop\Meera list\music"
album_art_folder = r"C:\Users\Devas\Desktop\Meera list\art"

# Get all jpg files in album art folder
# Note: Added support for .jpeg just in case
album_art_files = [f for f in os.listdir(album_art_folder) 
                   if f.lower().endswith('.jpg') or f.lower().endswith('.jpeg')]

if not album_art_files:
    raise Exception("❌ No .jpg or .jpeg files found in album art folder!")

# Loop through all mp3 files
for filename in os.listdir(mp3_folder):
    if filename.lower().endswith('.mp3'):
        mp3_path = os.path.join(mp3_folder, filename)

        # Pick a random album art
        random_art = random.choice(album_art_files)
        album_art_path = os.path.join(album_art_folder, random_art)

        # Load MP3 and add tags if missing
        audio = MP3(mp3_path, ID3=ID3)
        try:
            # Only add tags if they don't exist
            if audio.tags is None:
                audio.add_tags()
        except error:
            # This handles cases where tags might be corrupt
            pass 

        # --- TAGGING LOGIC ---
        
        # Remove existing album art if any
        audio.tags.delall("APIC")

        # Determine MIME type based on file extension
        mime_type = 'image/jpeg'
        if random_art.lower().endswith('.png'):
             mime_type = 'image/png'

        # Add new random album art
        with open(album_art_path, 'rb') as img:
            audio.tags.add(
                APIC(
                    encoding=3,
                    mime=mime_type,  # Use determined MIME type
                    type=3,          # 3 is for 'Front Cover'
                    desc='Cover',
                    data=img.read()
                )
            )

        # Save the updated MP3, explicitly forcing ID3 v2.3 for compatibility
        # This is a key change.
        audio.save(v2_version=3) 

        # Aggressive file system update: 
        # Update the file's access and modification timestamps.
        # This often helps Windows/OS File Explorer and media players see the change immediately.
        now = time.time()
        os.utime(mp3_path, (now, now))
        
        print(f"🎵 Added random cover ({random_art}) to: {filename}")

print("✅ All MP3s have random album art assigned! If you still don't see it, clear your music player's cache or restart your file explorer.")