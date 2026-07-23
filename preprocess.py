from music21 import converter, instrument, note, chord
import glob
import pickle


notes = []


midi_files = glob.glob(
    "midi_dataset/**/*.mid",
    recursive=True
)


print("MIDI files found:", len(midi_files))


for file in midi_files:

    print("Processing:", file)

    try:

        midi = converter.parse(file)


        parts = instrument.partitionByInstrument(midi)


        if parts:

            notes_to_parse = parts.parts[0].recurse()

        else:

            notes_to_parse = midi.flat.notes


        for element in notes_to_parse:


            # Normal notes

            if isinstance(element, note.Note):

                notes.append(
                    str(element.pitch)
                )


            # Correct chord conversion

            elif isinstance(element, chord.Chord):

                chord_notes = []

                for n in element.notes:

                    chord_notes.append(
                        str(n.pitch)
                    )


                notes.append(
                    ".".join(chord_notes)
                )


    except Exception as e:

        print("Skipped:", file)
        print(e)



print("Total notes:", len(notes))


with open("notes.pkl","wb") as file:

    pickle.dump(
        notes,
        file
    )


print("notes.pkl created")