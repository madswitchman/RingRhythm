from pydub import AudioSegment

sound = AudioSegment.from_mp3("Bell.mp3")

sound.export("Bell.wav", format="wav")

print("Conversion complete!")