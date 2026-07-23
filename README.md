# 🎵 AI Music Generation Using LSTM Deep Learning

## 📌 Project Overview

AI Music Generation is an Artificial Intelligence project that uses a Deep Learning model to create new music sequences automatically.

This project uses an LSTM (Long Short-Term Memory) neural network to learn patterns from classical MIDI music files. After training, the model generates new musical sequences and converts them into a playable MIDI file.

This project was developed as part of the **CodeAlpha Artificial Intelligence Internship**.

---

# 🚀 Features

- 🎼 Collects and processes MIDI music data
- 🎹 Extracts musical notes and chords using music21
- 🧠 Uses LSTM Deep Learning model for sequence learning
- 🎵 Generates new AI-created music
- 🎧 Converts generated sequences into MIDI format
- 💻 Provides an interactive Streamlit web application
- 📥 Allows users to download generated music files

---

# 🧠 Project Workflow

## 1. Dataset Collection

Classical MIDI music files are collected and used as training data for the AI model.

The dataset contains musical compositions in MIDI format.

---

## 2. MIDI Data Preprocessing

The MIDI files are processed using the `music21` library.

The system extracts:

- Musical notes
- Chord patterns
- Pitch sequences

The extracted musical information is converted into sequences suitable for training a neural network.

---

## 3. LSTM Model Training

A Long Short-Term Memory (LSTM) neural network is created using TensorFlow and Keras.

The model learns:

- Musical patterns
- Note relationships
- Sequence structures

After training, the model is saved and used for generating new music.

---

## 4. AI Music Generation

The trained LSTM model predicts new musical sequences based on previously learned patterns.

The generated sequence is converted into a MIDI file.

Output:

```
generated_music.mid
```

---

## 5. Music Playback

The generated MIDI file can be played using MIDI-compatible software such as:

- VLC Media Player with SoundFont support
- MuseScore

---

# 🛠️ Technologies Used

## Programming Language

- Python

## Artificial Intelligence

- TensorFlow
- Keras
- LSTM Neural Network

## Music Processing

- music21

## Data Processing

- NumPy
- Pickle

## Web Interface

- Streamlit

## Dataset

- Classical MIDI Music Dataset

---

# 📂 Project Structure

```
CodeAlpha_MusicGenerationAI

│
├── app.py                    # Streamlit application
├── download_dataset.py       # Dataset download script
├── preprocess.py             # MIDI preprocessing
├── train.py                  # LSTM model training
├── generate.py               # AI music generation
│
├── midi_dataset/             # MIDI training data
│
├── notes.pkl                 # Processed note sequences
├── music_model.h5            # Trained LSTM model
├── generated_music.mid       # Generated AI music
│
├── requirements.txt          # Required libraries
└── README.md                 # Project documentation
```

---

# ⚙️ Installation and Setup

## Step 1: Clone Repository

```bash
git clone YOUR_GITHUB_LINK
```

Navigate to the project folder:

```bash
cd CodeAlpha_MusicGenerationAI
```

---

## Step 2: Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

---

## Step 3: Install Required Libraries

Run:

```bash
pip install -r requirements.txt
```

---

# ▶️ How to Run the Project

## Generate Music Using AI

Run:

```bash
python generate.py
```

The model will generate:

```
generated_music.mid
```

---

## Run Streamlit Web Application

Run:

```bash
streamlit run app.py
```

The application will open in your browser.

Users can generate and download AI-created music.

---

# 🧬 Model Architecture

The project uses an LSTM-based neural network.

Architecture:

```
Input Musical Sequence

        ↓

LSTM Layer (256 Units)

        ↓

Dropout Layer

        ↓

LSTM Layer (256 Units)

        ↓

Dropout Layer

        ↓

Dense Layer

        ↓

Generated Music Sequence
```

---

# 🎼 Output

The final output of the project is an AI-generated MIDI music file.

Example:

```
generated_music.mid
```

The generated music contains new sequences created by the trained LSTM model.

---

# 📈 Future Improvements

Future enhancements include:

- Training on larger music datasets
- Improving music quality with more advanced models
- Using Transformer-based music generation
- Converting MIDI files into MP3 audio
- Adding genre selection options
- Adding real-time music generation controls

---

# 🎯 Learning Outcomes

This project helped implement:

- Artificial Intelligence concepts
- Deep Learning workflow
- LSTM sequence modeling
- MIDI data processing
- Music generation using neural networks
- Streamlit application development
- AI project deployment

---

# 👨‍💻 Author

**Zain Ali Shah**

Artificial Intelligence Intern

CodeAlpha Internship Program

---

# 📌 Internship Task

**Task 3: Music Generation with AI**

Organization:

**CodeAlpha**

---

# ⭐ Acknowledgement

I would like to thank CodeAlpha for providing this opportunity to work on a practical Artificial Intelligence project and gain experience with Deep Learning, data processing, and AI application development.