# ml-etudiant

## Description

Mini-projet Python de machine learning pour predire la reussite d'un etudiant selon ses heures d'etude et sa presence en cours. Le projet inclut visualisation des donnees, entrainement d'un modele de regression logistique et interface Tkinter pour tester les predictions.

## Structure du projet

```
ml-etudiant/
│── data.csv           # Dataset des etudiants
│── model.py           # Creation du modele ML
│── train.py           # Entrainement et sauvegarde du modele
│── visualize.py       # Graphiques pour visualiser les donnees
│── interface.py       # Interface graphique pour tester les predictions
└── README.md          # Ce fichier
```

## Fonctionnalites

- **Visualisation graphique** : nuage de points (heures d'etude vs reussite) et graphique en barres (presence en cours)
- **Modele ML** : regression logistique supervisee, evaluation de precision
- **Interface Tkinter** : entrer heures et presence, affichage du resultat (reussite ou echec)

## Installation et utilisation

### Cloner le depot :

```bash
git clone https://github.com/votre-username/ml-etudiant.git
cd ml-etudiant
```

### Installer les dependances :

```bash
pip install pandas scikit-learn matplotlib
```

### Entrainer le modele et le sauvegarder :

```bash
python train.py
```

### Visualiser les donnees (optionnel) :

```bash
python visualize.py
```

### Lancer l'interface graphique :

```bash
python interface.py
```

## Technologies utilisees

- Python 3
- Pandas
- Scikit-learn
- Matplotlib
- Tkinter

## Objectif

Apprendre les bases du machine learning supervise, manipuler des datasets, visualiser des donnees et creer une interface interactive pour tester les predictions.
