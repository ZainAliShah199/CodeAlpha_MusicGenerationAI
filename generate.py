import pickle
import numpy as np

from tensorflow.keras.models import load_model

from music21 import stream, note, chord



# Load trained model

model = load_model("music_model.h5")


# Load notes

with open("notes.pkl", "rb") as file:

    notes = pickle.load(file)



# Create mappings

pitchnames = sorted(set(notes))


note_to_int = {
    note: number
    for number, note in enumerate(pitchnames)
}


int_to_note = {
    number: note
    for number, note in enumerate(pitchnames)
}



# Select random starting sequence

start = np.random.randint(
    0,
    len(notes)-50
)


pattern = notes[start:start+50]


prediction_output = []
print("Generating music...")


# Generate notes

for i in range(200):


    prediction_input = [
        note_to_int[n]
        for n in pattern
    ]


    prediction_input = np.reshape(
        prediction_input,
        (1,50,1)
    )


    prediction_input = prediction_input / float(len(pitchnames))


    prediction = model.predict(
        prediction_input,
        verbose=0
    )


    index = np.argmax(prediction)


    result = int_to_note[index]
    print(result)

    prediction_output.append(result)


    pattern.append(result)

    pattern = pattern[1:]


print(prediction_output[:50])
print("Generated notes:", len(prediction_output))



# Convert notes to MIDI

from music21 import stream, note, chord


midi_stream = stream.Stream()


for element in prediction_output:

    try:

        # Handle generated chords like 0.1.5

        if "." in element:


            numbers = element.split(".")


            chord_notes = []


            for number in numbers:

                pitch_number = int(number)


                # Convert pitch class to MIDI pitch

                new_note = note.Note(
                    pitch_number + 60
                )


                chord_notes.append(
                    new_note
                )


            new_chord = chord.Chord(
                chord_notes
            )


            midi_stream.append(
                new_chord
            )


        else:


            # Normal note

            new_note = note.Note(element)


            midi_stream.append(
                new_note
            )


    except Exception:

        continue



midi_stream.write(
    "midi",
    fp="generated_music.mid"
)


print("Music generated successfully!")