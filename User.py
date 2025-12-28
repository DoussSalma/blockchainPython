import hashlib
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.backends import default_backend


class User:
    """Classe représentant un utilisateur avec ses clés publique et privée"""
    
    def __init__(self, nom: str):
        self.nom = nom
        # Génération des clés RSA
        self.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048,
            backend=default_backend()
        )
        self.public_key = self.private_key.public_key()
        
        # Conversion des clés en format PEM pour stockage
        self.public_key_pem = self.public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        ).decode()
        
        self.private_key_pem = self.private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        ).decode()
    
    def get_address(self) -> str:
        """Retourne l'adresse (hash de la clé publique)"""
        return hashlib.sha256(self.public_key_pem.encode()).hexdigest()[:40]
    
    def afficher_info(self):
        """Affiche les informations de l'utilisateur"""
        print(f"👤 Utilisateur: {self.nom}")
        print(f"   Adresse: {self.get_address()[:20]}...")

