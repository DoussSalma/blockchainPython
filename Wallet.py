import json
import base64
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from User import User


class Wallet:
    """Classe représentant un portefeuille"""
    
    def __init__(self, user: User):
        self.user = user
        self.public_key = user.public_key
        self.private_key = user.private_key
        self.public_key_pem = user.public_key_pem
        self.private_key_pem = user.private_key_pem
        self.address = user.get_address()
        self.historique_transactions = []
    
    def signer(self, message: str) -> str:
        """Signe un message avec la clé privée"""
        signature = self.private_key.sign(
            message.encode(),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        return base64.b64encode(signature).decode()
    
    def ajouter_transaction_historique(self, transaction):
        """Ajoute une transaction à l'historique"""
        self.historique_transactions.append({
            'type': 'envoi' if transaction.adresse_emetteur == self.address else 'reception',
            'montant': transaction.montant,
            'timestamp': transaction.time,
            'hash': transaction.hash_transaction()
        })
    
    def save_local_copy(self, filename: str):
        """Sauvegarde locale du portefeuille"""
        wallet_data = {
            'nom': self.user.nom,
            'address': self.address,
            'public_key': self.public_key_pem,
            'private_key': self.private_key_pem,
            'historique': self.historique_transactions
        }
        with open(filename, 'w') as f:
            json.dump(wallet_data, f, indent=4)
        print(f"✓ Portefeuille de {self.user.nom} sauvegardé dans {filename}")
    
    @staticmethod
    def load_from_file(filename: str):
        """Charge un portefeuille depuis un fichier"""
        with open(filename, 'r') as f:
            data = json.load(f)
        print(f"✓ Portefeuille chargé depuis {filename}")
        return data

