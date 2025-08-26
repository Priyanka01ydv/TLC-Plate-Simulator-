import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import random

st.set_page_config(page_title="TLC Simulator", page_icon="🌙", layout="centered")

# --- Custom CSS for Lana aesthetic ---
st.markdown(
    """
    <style>
    body {
        background: linear-gradient(to bottom, #faf5f8, #e9edf1);
        color: #2c2c2c;
        font-family: 'Georgia', serif;
    }
    .stButton>button {
        background-color: #e3c9d2;
        color: black;
        border-radius: 12px;
        border: none;
        padding: 0.5em 1em;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #d9b8c3;
        transform: scale(1.02);
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("TLC Plate Simulator 🌙")
st.markdown("A dreamy little chromatography playground — where chemistry feels like a song by Lana Del Rey.")

# --- User Inputs ---
num_compounds = st.slider("Number of compounds", 1, 6, 3)
solvent_polarity = st.slider("Solvent polarity (0 = nonpolar, 1 = polar)", 0.0, 1.0, 0.5)
run_button = st.button("✨ Run TLC")

# --- TLC Simulation ---
if run_button:
    fig, ax = plt.subplots(figsize=(2, 6))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # TLC Plate Background (soft cream)
    ax.set_facecolor("#fdfbf9")
    ax.axhline(0.05, color="#aaa", linestyle="--", linewidth=0.8)  # baseline

    for i in range(num_compounds):
        # Random Rf value influenced by solvent polarity
        rf_value = np.clip(random.uniform(0.1, 0.9) * (0.5 + solvent_polarity), 0.05, 0.95)
        color = random.choice(["#c38eb4", "#91a8d0", "#e6b2c6", "#a9cce3", "#fad6d6"])
        ax.scatter(0.5, rf_value, s=200, color=color, alpha=0.8, edgecolors="white", linewidth=1.5)

    st.pyplot(fig)

    st.markdown(
        f"""
        **Notes:**  
        - Higher solvent polarity generally moves spots **further up** the plate.  
        - Each spot is a compound with a unique Rf value.  
        - Just like a Lana song, separation is subtle, hazy, and a little romantic. 🌙
        """
    )
