# 🎁 Projet Gestion de Cadeaux

Un système de gestion de cadeaux implémentant plusieurs design patterns classiques en Python.

## 📋 Description

Ce projet illustre l'utilisation de plusieurs patterns de conception pour gérer un système de création, décoration et livraison de cadeaux. Il simule un atelier de fabrication de cadeaux (inspiré du Père Noël) avec des lutins observateurs, différents modes de livraison et des options de personnalisation.

## 🏗️ Architecture et Design Patterns

Le projet implémente les patterns suivants :

### 1. **Factory Pattern** (`factory/`)
Création de différents types de cadeaux de manière flexible.
- `FabriqueCadeau` : Interface abstraite pour les fabriques
- `FabriqueJouet` : Fabrique de jouets
- `FabriqueLivre` : Fabrique de livres

### 2. **Decorator Pattern** (`decorator/`)
Ajout de fonctionnalités aux cadeaux (emballage, ruban, message).
- `DecorateurCadeau` : Décorateur de base
- `Emballage` : Ajoute un emballage au cadeau
- `Ruban` : Ajoute un ruban décoratif
- `Message` : Ajoute une carte de message

### 3. **Strategy Pattern** (`strategy/`)
Différentes stratégies de livraison des cadeaux.
- `StrategieLivraison` : Interface pour les stratégies
- `Drone` : Livraison par drone
- `Rennes` : Livraison par rennes
- `Traineau` : Livraison par traîneau
- `ContexteLivraison` : Contexte gérant la stratégie choisie

### 4. **Observer Pattern** (`observer/`)
Notification des lutins lors de changements dans l'atelier.
- `Observateur` : Interface pour les observateurs
- `Atelier` : Sujet observé (notifie les lutins)
- `Lutin` : Observateur (reçoit les notifications)

### 5. **Command Pattern** (`command/`)
Encapsulation des commandes de cadeaux.
- `Commande` : Gestion des commandes de fabrication

### 6. **Facade Pattern** (`facade/`)
Simplification de l'interface du système complexe.
- `FacadeCadeau` : Point d'entrée simplifié orchestrant tous les patterns

## 📁 Structure du Projet

```
cadeaux_project/
│
├── cadeau/                 # Classes de base des cadeaux
│   ├── cadeau.py          # Interface Cadeau
│   ├── jouet.py           # Implémentation Jouet
│   └── livre.py           # Implémentation Livre
│
├── factory/                # Pattern Factory
│   ├── fabrique_cadeau.py
│   ├── fabrique_jouet.py
│   └── fabrique_livre.py
│
├── decorator/              # Pattern Decorator
│   ├── decorateur_cadeau.py
│   ├── emballage.py
│   ├── message.py
│   └── ruban.py
│
├── strategy/               # Pattern Strategy
│   ├── strategie_livraison.py
│   ├── contexte_livraison.py
│   ├── drone.py
│   ├── rennes.py
│   └── traineau.py
│
├── observer/               # Pattern Observer
│   ├── observateur.py
│   ├── atelier.py
│   └── lutin.py
│
├── command/                # Pattern Command
│   └── commande.py
│
├── facade/                 # Pattern Facade
│   └── facade_cadeau.py
│
└── main.py                 # Point d'entrée de l'application
```

## 🚀 Installation et Utilisation

### Prérequis
- Python 3.7 ou supérieur

### Installation

```bash
# Cloner le projet
git clone <url-du-projet>
cd cadeaux_project

# Aucune dépendance externe requise
```

### Exécution

```bash
python main.py
```

### Exemple d'utilisation

```python
from facade.facade_cadeau import FacadeCadeau
from factory.fabrique_jouet import FabriqueJouet
from factory.fabrique_livre import FabriqueLivre
from strategy.drone import Drone
from strategy.rennes import Rennes

# Utilisation simple via la facade
facade = FacadeCadeau()

# Commander un jouet livré par drone
facade.commander_cadeau(FabriqueJouet(), Drone())

# Commander un livre livré par rennes
facade.commander_cadeau(FabriqueLivre(), Rennes())
```

### Utilisation avancée

```python
from factory.fabrique_jouet import FabriqueJouet
from decorator.emballage import Emballage
from decorator.ruban import Ruban
from decorator.message import Message
from strategy.contexte_livraison import ContexteLivraison
from strategy.traineau import Traineau

# Créer un cadeau
fabrique = FabriqueJouet()
cadeau = fabrique.creer_cadeau()

# Décorer le cadeau
cadeau = Emballage(cadeau)
cadeau = Ruban(cadeau)
cadeau = Message(cadeau, "Joyeux Noël !")

# Afficher le cadeau décoré
print(cadeau.afficher())

# Livrer avec une stratégie spécifique
contexte = ContexteLivraison(Traineau())
contexte.executer_livraison()
```

## 🎯 Objectifs Pédagogiques

Ce projet a été créé dans le cadre d'un cours de conception logicielle (UML/Design Patterns) pour illustrer :

1. **Séparation des responsabilités** : Chaque pattern gère un aspect spécifique
2. **Extensibilité** : Facile d'ajouter de nouveaux types de cadeaux, décorations ou modes de livraison
3. **Réutilisabilité** : Les composants peuvent être combinés de différentes manières
4. **Maintenabilité** : Code structuré et organisé selon des principes reconnus
5. **Principes SOLID** : Application des principes de conception orientée objet

## 🔧 Extension du Projet

### Ajouter un nouveau type de cadeau

1. Créer une nouvelle classe dans `cadeau/`
2. Créer une fabrique correspondante dans `factory/`
3. Utiliser la nouvelle fabrique avec la facade

### Ajouter un nouveau décorateur

1. Créer une nouvelle classe héritant de `DecorateurCadeau` dans `decorator/`
2. Implémenter la méthode `afficher()`

### Ajouter une nouvelle stratégie de livraison

1. Créer une nouvelle classe implémentant `StrategieLivraison` dans `strategy/`
2. Implémenter la méthode `livrer()`
