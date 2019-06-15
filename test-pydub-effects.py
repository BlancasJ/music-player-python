from pydub import AudioSegment
from pydub.playback import play

# Load an audio file (provide your own .m4a or .mp3 file)
song = AudioSegment.from_file('sample.m4a', 'm4a')

# Duration
length_minutes = len(song) / 60000
print(f"Length: {length_minutes:.2f} minutes")

# Slicing
first_10_seconds = song[:20000]
last_5_seconds = song[-15000:]

# Volume adjustment
beginning = first_10_seconds + 6   # boost volume by 6dB
end = last_5_seconds - 3           # reduce volume by 3dB

# Concatenation
without_the_middle = beginning + end
print(f"Duration: {without_the_middle.duration_seconds:.2f} seconds")

# Reverse
backwards = song.reverse()

# Crossfade
with_style = beginning.append(end, crossfade=15000)

# Repeat
do_it_over = with_style * 2

# Fade in/out
awesome = do_it_over.fade_in(5000).fade_out(15000)

# Split into 5-second slices
slices = song[::5000]

# Play the result
play(song)
