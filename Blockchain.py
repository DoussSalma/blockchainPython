import time
from Block import Block
from Transaction import Transaction


class Blockchain:
    """Classe représentant la chaîne de blocs"""
    
    def __init__(self, difficulty: int = 4):
        self.chain = []
        self.difficulty = difficulty
        self.pending_transactions = []  # Transactions pour le prochain bloc (récompenses et initiales)
        self.transactions_non_validees = []  # Transactions créées mais pas validées par un mineur
        self.mining_reward = 3.125  # Récompense de minage
        self.genesis_block()
    
    def genesis_block(self):
        """Crée le bloc genesis (bloc 0 - contiendra les transactions initiales)"""
        genesis = Block(
            index=0,
            nonce=0,
            prev_hash="0" * 64,
            transactions=[],  # Sera rempli avec les transactions initiales
            magic_number=0,
            miner_signature=None,
            miner_nom="Genesis"
        )
        # Pas de Proof of Work pour le genesis
        genesis.current_hash = genesis.hash_block()
        self.chain.append(genesis)
        print("✅ Bloc Genesis créé (bloc 0 - transactions initiales)\n")
    
    def finaliser_genesis(self):
        """Finalise le bloc genesis avec toutes les transactions initiales"""
        if len(self.pending_transactions) > 0:
            # Mettre toutes les transactions initiales dans le bloc genesis
            self.chain[0].transactions = self.pending_transactions.copy()
            self.chain[0].tx_hash = self.chain[0].hash_transactions()
            self.chain[0].current_hash = self.chain[0].hash_block()
            self.pending_transactions = []
            print(f"✅ Bloc Genesis finalisé avec {len(self.chain[0].transactions)} transactions initiales\n")
    
    def verifier_chaine(self) -> bool:
        """Vérifie l'intégrité de toute la chaîne"""
        print(f"\n{'='*70}")
        print("🔍 VÉRIFICATION DE LA BLOCKCHAIN")
        print(f"{'='*70}")
        
        # Vérifier à partir du bloc 1 (pas le genesis)
        for i in range(1, len(self.chain)):
            bloc_actuel = self.chain[i]
            bloc_precedent = self.chain[i-1]
            
            if not bloc_actuel.verifier_liaison(bloc_precedent):
                print(f"❌ Bloc {i}: Liaison invalide")
                return False
            
            if bloc_actuel.current_hash != bloc_actuel.hash_block():
                print(f"❌ Bloc {i}: Hash invalide")
                return False
            
            if not bloc_actuel.current_hash.startswith("0" * self.difficulty):
                print(f"❌ Bloc {i}: Proof of Work invalide")
                return False
            
            print(f"✅ Bloc {i}: Valide")
        
        print(f"✅ Bloc 0 (Genesis): Valide")
        print(f"{'='*70}")
        print("✅ BLOCKCHAIN ENTIÈREMENT VALIDE!")
        print(f"{'='*70}\n")
        return True
    
    def calculer_solde(self, address: str) -> float:
        """Calcule le solde d'une adresse en parcourant toute la blockchain"""
        solde = 0.0
        
        # Parcourir tous les blocs de la chaîne
        for bloc in self.chain:
            for tx in bloc.transactions:
                # Si l'adresse est l'émetteur, on débite
                if tx.adresse_emetteur == address:
                    solde -= (tx.montant + tx.frais)
                # Si l'adresse est le destinataire, on crédite
                if tx.adresse_destinataire == address:
                    solde += tx.montant
        
        # Ajouter les transactions en attente (récompenses)
        for tx in self.pending_transactions:
            if tx.adresse_emetteur == address:
                solde -= (tx.montant + tx.frais)
            if tx.adresse_destinataire == address:
                solde += tx.montant
        
        return solde
    
    def afficher_chaine(self):
        """Affiche toute la blockchain"""
        print(f"\n{'='*80}")
        print(f"{' '*25}🔗 BLOCKCHAIN COMPLÈTE 🔗")
        print(f"{'='*80}\n")
        
        for i, bloc in enumerate(self.chain):
            print(f"{'█'*80}")
            print(f"📦 BLOC #{bloc.index} - Miné par: {bloc.miner_nom}")
            print(f"{'█'*80}")
            print(f"⏰ Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(bloc.timestamp))}")
            print(f"🔗 Hash précédent: {bloc.prev_hash[:64]}")
            print(f"🔐 Hash actuel:    {bloc.current_hash[:64]}")
            print(f"🎲 Nonce: {bloc.nonce} | Magic: {bloc.magic_number}")
            print(f"📊 Transactions: {len(bloc.transactions)}")
            
            if bloc.transactions:
                print(f"\n{'-'*80}")
                print("💸 TRANSACTIONS:")
                for j, tx in enumerate(bloc.transactions, 1):
                    print(f"\n  [{j}] {tx.nom_emetteur} → {tx.nom_destinataire}")
                    print(f"      Montant: {tx.montant} BTC | Frais: {tx.frais} BTC")
                    print(f"      Hash: {tx.hash_transaction()[:40]}...")
            
            print(f"\n")
        
        print(f"{'='*80}\n")