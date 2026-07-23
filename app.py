import streamlit as st
import subprocess
import os


st.set_page_config(
    page_title="AI Music Generator",
    page_icon="🎵"
)


st.title("🎵 AI Music Generation Using LSTM")

st.write(
    """
    This application uses a trained LSTM Deep Learning model
    to generate new music sequences from learned MIDI patterns.
    """
)


st.divider()


if st.button("🎼 Generate New Music"):

    with st.spinner("Generating music... Please wait"):

        subprocess.run(
            ["python", "generate.py"]
        )


    if os.path.exists("generated_music.mid"):

        st.success(
            "Music generated successfully!"
        )


        with open(
            "generated_music.mid",
            "rb"
        ) as file:


            st.download_button(
                label="⬇️ Download Generated MIDI",
                data=file,
                file_name="generated_music.mid",
                mime="audio/midi"
            )


    else:

        st.error(
            "Music generation failed."
        )


st.divider()


st.subheader("Project Information")

st.write(
    """
    Technologies Used:

    - Python
    - TensorFlow
    - Keras
    - LSTM Neural Network
    - music21
    - Streamlit
    """
)