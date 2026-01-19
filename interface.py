import tkinter as tk
from importlib.metadata import entry_points
from tkinter import messagebox
import joblib

model = joblib.load('model.pkl')

def predict():
    try:
        heures = float(entry_heures.get())
        presence = int(entry_presence.get())
        if presence not in [0,1]:
            raise ValueError("la presence doit etre 0 ou 1")
        pred = model.predict([[heures, presence]])[0]
        if pred == 1:
            messagebox.showinfo("resultat :l'etudiant va reussir")
        else:
            messagebox.showinfo("resultat :l'etudiant va echouer")
    except ValueError:
        messagebox.showerror("erreur : veuillez entrer les valeurs valides")
root = tk.Tk()
root.title("prediction de reussite d'un etudiant")
root.geometry("350x250")
root.resizable(False, False)

label_heures = tk.Label(root, text="heures d'etude")
label_heures.pack()

entry_heures = tk.Entry(root)
entry_heures.pack()

label_presence = tk.Label(root, text="presence d'un etudiant(0 ou 1)")
label_presence.pack()

entry_presence = tk.Entry(root)
entry_presence.pack()

btn = tk.Button(root, text="predire", command=predict , width=15, height=2,bg="light green")
btn.pack(pady=20)
root.mainloop()