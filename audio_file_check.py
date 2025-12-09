    # Remmoves all albumer 


import os
from mutagen.mp3 import MP3
from mutagen.id3 import ID3NoHeaderError

folder = r"C:\Users\Devas\Desktop\Final Audio Sync"

for filename in os.listdir(folder):
    if filename.lower().endswith('.mp3'):
        mp3_path = os.path.join(folder, filename)
        try:
            audio = MP3(mp3_path)
            audio.delete()
            audio.save()
            print(f"All audio tags removed from: {filename}")
        except ID3NoHeaderError:
            print(f"No ID3 tags found in: {filename}")
        except Exception as e:
            print(f"Error with {filename}: {e}")