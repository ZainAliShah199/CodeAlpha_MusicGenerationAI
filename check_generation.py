import pickle

with open("notes.pkl","rb") as f:
    notes = pickle.load(f)

print(notes[:30])