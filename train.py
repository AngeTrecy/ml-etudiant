import pandas as pd
import joblib # enregister le modele entrainee
from sklearn.model_selection import train_test_split # separes l'entrainement du test
from model import create_model


df = pd.read_csv('data.csv')
x = df[["heures_etude","presence_cours"]]
y =df["reussite"]

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=42)
model = create_model()
model.fit(x_train, y_train)

score = model.score(x_test, y_test)
print ("precision du modele: ", score)

exemple =[[7,1]]
pred=model.predict(exemple)
print("Etudiant : heure =7, presence=1 -> reussite: ",pred[0])

joblib.dump(model, 'model.pkl')
print("modele sauvegarde dans le fichier model.pkl")