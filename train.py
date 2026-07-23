import pickle
import numpy as np

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.utils import to_categorical


# Load processed notes

with open("notes.pkl", "rb") as file:
    notes = pickle.load(file)


print("Total notes:", len(notes))


# Create mapping

pitchnames = sorted(set(notes))

note_to_int = {
    note: number
    for number, note in enumerate(pitchnames)
}


int_to_note = {
    number: note
    for number, note in enumerate(pitchnames)
}


# Sequence length

sequence_length = 50


network_input = []
network_output = []


# Create training data

for i in range(len(notes) - sequence_length):

    sequence = notes[i:i + sequence_length]

    output = notes[i + sequence_length]


    network_input.append(
        [
            note_to_int[n]
            for n in sequence
        ]
    )


    network_output.append(
        note_to_int[output]
    )


print("Training patterns:", len(network_input))


# Convert to numpy

network_input = np.reshape(
    network_input,
    (
        len(network_input),
        sequence_length,
        1
    )
)


# Normalize

network_input = network_input / float(len(pitchnames))


network_output = to_categorical(
    network_output
)


# Build LSTM Model

model = Sequential()


model.add(
    LSTM(
        256,
        input_shape=(
            network_input.shape[1],
            network_input.shape[2]
        ),
        return_sequences=True
    )
)


model.add(
    Dropout(0.3)
)


model.add(
    LSTM(256)
)


model.add(
    Dropout(0.3)
)


model.add(
    Dense(
        network_output.shape[1],
        activation="softmax"
    )
)


model.compile(
    loss="categorical_crossentropy",
    optimizer="adam"
)


model.summary()


# Train model

model.fit(
    network_input,
    network_output,
    epochs=50,
    batch_size=64
)


# Save model

model.save(
    "music_model.h5"
)


print("Model saved successfully!")