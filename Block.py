import hashlib
import time


class Block:
    """Classe représentant un bloc dans la blockchain"""
    
    def __init__(self, index: int, nonce: int, prev_hash: str, transactions: list,
                 magic_number: int, miner_signature: str = None,
                 miner_nom: str = "Anonyme"):
        self.index = index
        self.nonce = nonce
        self.prev_hash = prev_hash
        self.transactions = transactions
        self.tx_hash = self.hash_transactions()
        self.magic_number = magic_number
        self.miner_signature = miner_signature
        self.miner_nom = miner_nom
        self.current_hash = self.hash_block()
        self.timestamp = time.time()
    
    def hash_transactions(self) -> str:
        """Calcule le hash de toutes les transactions du bloc"""
        if not self.transactions:
            return hashlib.sha256("".encode()).hexdigest()
        
        tx_string = ""
        for tx in self.transactions:
            tx_string += tx.hash_transaction()
        
        return hashlib.sha256(tx_string.encode()).hexdigest()
    
    def hash_block(self) -> str:
        """Calcule le hash du bloc"""
        block_content = f"{self.prev_hash}{self.tx_hash}{self.nonce}{self.magic_number}"
        return hashlib.sha256(block_content.encode()).hexdigest()
    
    def proof_of_work(self, difficulty: int = 4):
        """Implémentation du Proof of Work"""
        target = "0" * difficulty
        print(f"⛏️  Minage par {self.miner_nom} (difficulté: {difficulty})...", end="")
        
        while True:
            self.current_hash = self.hash_block()
            if self.current_hash.startswith(target):
                print(f" ✅ Bloc miné! Nonce: {self.nonce}")
                break
            self.nonce += 1
    
    def signer_bloc(self, wallet):
        """Le mineur signe le bloc"""
        message = self.current_hash
        self.miner_signature = wallet.signer(message)
    
    def verifier_liaison(self, prev_block) -> bool:
        """Vérifie que le bloc est bien lié au bloc précédent"""
        if self.prev_hash != prev_block.current_hash:
            print(f"❌ Erreur: Liaison rompue entre blocs")
            return False
        return True
    
    def corps(self) -> dict:
        """Retourne le corps du bloc"""
        return {
            'index': self.index,
            'nonce': self.nonce,
            'prev_hash': self.prev_hash[:20] + "...",
            'current_hash': self.current_hash[:20] + "...",
            'tx_hash': self.tx_hash[:20] + "...",
            'transactions': [tx.to_dict() for tx in self.transactions],
            'magic_number': self.magic_number,
            'miner_nom': self.miner_nom,
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(self.timestamp))
        }
