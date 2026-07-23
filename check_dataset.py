import glob

files = glob.glob(
    "midi_dataset/**/*.mid",
    recursive=True
)

print("Total MIDI files:", len(files))

for file in files[:10]:
    print(file)