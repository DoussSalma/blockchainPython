class Mempool:
    """
    Classe représentant le Mempool (salle d'attente des transactions)
    
    Le mempool stocke les transactions validées mais non encore incluses dans un bloc.
    C'est une étape intermédiaire entre la création et la confirmation sur la blockchain.
    """
    
    def __init__(self):
        self.transactions_en_attente = []  # Transactions validées, en attente d'être minées
        self.max_transactions_par_bloc = 3  # Capacité d'un bloc
    
    def ajouter_transaction(self, transaction):
        """Ajoute une transaction validée au mempool"""
        if transaction not in self.transactions_en_attente:
            self.transactions_en_attente.append(transaction)
            print(f"📬 Transaction ajoutée au MEMPOOL: {transaction.nom_emetteur} → {transaction.nom_destinataire}")
            return True
        return False
    
    def nombre_transactions(self):
        """Retourne le nombre de transactions dans le mempool"""
        return len(self.transactions_en_attente)
    
    def est_plein(self):
        """Vérifie si le mempool a assez de transactions pour créer un bloc"""
        return len(self.transactions_en_attente) >= self.max_transactions_par_bloc
    
    def obtenir_transactions_pour_bloc(self):
        """
        Récupère les transactions pour créer un bloc
        Retourne les 3 premières transactions et les retire du mempool
        """
        if not self.est_plein():
            return None
        
        # Prendre les 3 premières transactions
        transactions_bloc = self.transactions_en_attente[:self.max_transactions_par_bloc]
        
        # Les retirer du mempool
        self.transactions_en_attente = self.transactions_en_attente[self.max_transactions_par_bloc:]
        
        return transactions_bloc
    
    def est_vide(self):
        """Vérifie si le mempool est vide"""
        return len(self.transactions_en_attente) == 0
    
    def afficher_etat(self):
        """Affiche l'état actuel du mempool"""
        print(f"\n{'='*70}")
        print(f"📬 ÉTAT DU MEMPOOL")
        print(f"{'='*70}")
        print(f"Transactions en attente: {len(self.transactions_en_attente)}/{self.max_transactions_par_bloc}")
        
        if self.transactions_en_attente:
            print("\nTransactions dans le mempool:")
            for i, tx in enumerate(self.transactions_en_attente, 1):
                print(f"  [{i}] {tx.nom_emetteur} → {tx.nom_destinataire}: {tx.montant} BTC (frais: {tx.frais})")
        else:
            print("Mempool vide")
        
        print(f"{'='*70}\n")