from observer.atelier import Atelier
from observer.lutin import Lutin
from decorator.emballage import Emballage
from decorator.ruban import Ruban
from decorator.message import Message
from strategy.contexte_livraison import ContexteLivraison

class FacadeCadeau:
  def __init__(self):
    self.atelier = Atelier()
    self.atelier.ajouter_observateur(Lutin())

  def commander_cadeau(self, fabrique, strategie):
    cadeau = self.atelier.creer_cadeau(fabrique)
    cadeau = Emballage(Ruban(Message(cadeau)))
    livraison = ContexteLivraison(strategie)
    livraison.livrer(cadeau)

    print(f"Prix total : {cadeau.prix()} €")
    return cadeau
