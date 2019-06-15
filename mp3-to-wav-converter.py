import shutil
import os
from pydub import AudioSegment

output_dir = "./converted"

try:
    os.stat(output_dir)
except:
    os.mkdir(output_dir)

src = "song.mp3"
dst = "song.wav"

sound = AudioSegment.from_mp3(src)
sound.export(dst, format="wav")

shutil.move(dst, output_dir)
