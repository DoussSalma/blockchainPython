from User import User


class Mineur(User):
    """Classe Mineur qui hérite de User - Responsable du minage et signature des blocs"""
    
    def __init__(self, nom: str):
        super().__init__(nom)
        self.blocs_mines = 0
        self.recompenses_totales = 0.0
        self.frais_collectes = 0.0
    
    def incrementer_blocs_mines(self):
        """Incrémente le nombre de blocs minés"""
        self.blocs_mines += 1
    
    def ajouter_recompense(self, montant: float):
        """Ajoute une récompense au total"""
        self.recompenses_totales += montant
    
    def gains_total(self) -> float:
        """Retourne les gains totaux (récompenses + frais)"""
        return self.recompenses_totales + self.frais_collectes
    
    def afficher_statistiques(self):
        """Affiche les statistiques du mineur"""
        print(f"\n{'='*70}")
        print(f"⛏️  STATISTIQUES DU MINEUR: {self.nom}")
        print(f"{'='*70}")
        print(f"Adresse: {self.get_address()}")
        print(f"Blocs minés: {self.blocs_mines}")
        print(f"Récompenses de minage: {self.recompenses_totales:.6f} BTC")
        print(f"Frais collectés: {self.frais_collectes:.6f} BTC")
        print(f"GAINS TOTAUX: {self.gains_total():.6f} BTC")
        print(f"{'='*70}\n")
