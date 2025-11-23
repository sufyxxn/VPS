import soundfile as sf
import numpy as np
from kokoro import KPipeline

# Initialize the pipeline
# 'a' = American English, 'b' = British English
pipeline = KPipeline(lang_code='a') 

# The text you want to convert
text = """
hello; i am 'ken'
"""

# Generate audio
print("Generating audio...")
generator = pipeline(
    text, 
    voice='af_nicole',
    speed=1, 
    split_pattern=r'\n+'
)

# 1. Collect all audio segments into a list
audio_pieces = []
for i, (gs, ps, audio) in enumerate(generator):
    audio_pieces.append(audio)
    print(f"Processed chunk {i}")

# 2. Concatenate them into a single array
if audio_pieces:
    final_audio = np.concatenate(audio_pieces)

    # 3. Save the single result file
    sf.write('final_audio.wav', final_audio, 24000)
    print("Success! Saved to final_audio.wav")
else:
    print("No audio generated.")