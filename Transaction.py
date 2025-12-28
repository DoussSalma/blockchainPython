import hashlib
import time
import base64
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.backends import default_backend


class Transaction:
    """Classe représentant une transaction"""
    
    def __init__(self, adresse_emetteur: str, adresse_destinataire: str, 
                 montant: float, frais: float = 0.0, nom_emetteur: str = "Anonyme", 
                 nom_destinataire: str = "Anonyme", wallet_emetteur=None):
        self.adresse_emetteur = adresse_emetteur
        self.adresse_destinataire = adresse_destinataire
        self.nom_emetteur = nom_emetteur
        self.nom_destinataire = nom_destinataire
        self.montant = montant
        self.frais = frais
        self.montant_total = montant + frais
        self.time = time.time()
        self.corps = self.creer_corps()
        self.signature = None
        self.validee = False  # État de validation
        self.mineur_validateur = None  # Quel mineur l'a validée
        
        if wallet_emetteur:
            self.signer_transaction(wallet_emetteur)
    
    def creer_corps(self) -> str:
        """Crée le corps de la transaction"""
        return f"{self.adresse_emetteur}|{self.adresse_destinataire}|{self.montant}|{self.frais}|{self.time}"
    
    def hash_transaction(self) -> str:
        """Calcule le hash de la transaction"""
        return hashlib.sha256(self.corps.encode()).hexdigest()
    
    def signer_transaction(self, wallet):
        """Signe la transaction avec la clé privée de l'émetteur"""
        message = self.corps
        self.signature = wallet.signer(message)
    
    def verifier_signature(self, public_key_pem: str) -> bool:
        """Vérifie la signature de la transaction"""
        if not self.signature:
            return False
        
        try:
            public_key = serialization.load_pem_public_key(
                public_key_pem.encode(),
                backend=default_backend()
            )
            
            signature_bytes = base64.b64decode(self.signature)
            public_key.verify(
                signature_bytes,
                self.corps.encode(),
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            return True
        except Exception as e:
            return False
    
    def verifier_integrite(self) -> bool:
        """Vérifie l'intégrité de la transaction"""
        if self.montant <= 0:
            print(f"❌ Montant invalide: {self.montant}")
            return False
        
        if not self.adresse_emetteur or not self.adresse_destinataire:
            print("❌ Adresses invalides")
            return False
        
        if not self.signature and self.adresse_emetteur != "RESEAU":
            print("❌ Transaction non signée")
            return False
        
        return True
    
    def to_dict(self):
        return {
            'nom_emetteur': self.nom_emetteur,
            'nom_destinataire': self.nom_destinataire,
            'adresse_emetteur': self.adresse_emetteur[:20] + "...",
            'adresse_destinataire': self.adresse_destinataire[:20] + "...",
            'montant': self.montant,
            'frais': self.frais,
            'montant_total': self.montant_total,
            'time': time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(self.time)),
            'hash': self.hash_transaction()[:20] + "..."
        }
    
    def afficher(self):
        """Affiche les détails de la transaction"""
        print(f"  💸 {self.nom_emetteur} → {self.nom_destinataire}")
        print(f"     Montant: {self.montant} BTC | Frais: {self.frais} BTC | Total: {self.montant_total} BTC")

