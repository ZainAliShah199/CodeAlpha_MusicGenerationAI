import pickle


with open("notes.pkl","rb") as file:

    notes = pickle.load(file)


print("Number of notes:", len(notes))

print("First 20 notes:")

print(notes[:20])