#on commence par importer le modele d'apprentissage  supervise regression logistique
from sklearn.linear_model import LogisticRegression

def create_model():
    model = LogisticRegression() # model peut apprendre predire et donner le score
    return model
