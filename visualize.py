import pandas as pd
import matplotlib.pyplot as plt #plt pour faire  les graphique


df = pd.read_csv("data.csv") #variable qui contient le tableau (dataframe)

#heures vs reussite
plt.scatter(df["heures_etude"], df["reussite"]) # pour la ceation d'un graphique de nuage de points
plt.xlabel("heures_etude")
plt.ylabel("reussite (1=oui,0=non")
plt.title("relation entre heure d'etude et de reussite ")
plt.grid(True)
plt.show()

#presence vs reussite
plt.figure()
presence = df.groupby("presence_cours")["reussite"].mean() # regroupe les ligne par 0 et 1
presence.plot(kind="bar")
plt.xlabel("presence_cours")
plt.ylabel("taux de reussite moyen ")
plt.title("influence de la presence en cours")
plt.grid(True)
plt.show()

