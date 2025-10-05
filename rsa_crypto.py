"""
RSA Cryptography Module
Implements RSA encryption/decryption with key management
Author: [Your Name]
Date: October 2025
"""

from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
import os

class RSACrypto:
    """
    RSA Encryption and Decryption Handler
    Provides methods for key generation, encryption, decryption, and key management
    """
    
    def __init__(self, key_size=2048):
        """
        Initialize RSA Crypto Handler
        
        Args:
            key_size (int): Size of RSA key in bits (default: 2048)
        """
        self.key_size = key_size
        self.private_key = None
        self.public_key = None
    
    def generate_keys(self):
        """
        Generate RSA public and private key pair
        
        Returns:
            tuple: (private_key, public_key)
        """
        self.private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=self.key_size,
            backend=default_backend()
        )
        self.public_key = self.private_key.public_key()
        print(f"✓ RSA-{self.key_size} Key pair generated successfully")
        return self.private_key, self.public_key
    
    def save_private_key(self, filename, password=None):
        """
        Save private key to PEM file
        
        Args:
            filename (str): Path to save the private key
            password (str, optional): Password to encrypt the key
        """
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        
        encryption_algorithm = serialization.NoEncryption()
        if password:
            encryption_algorithm = serialization.BestAvailableEncryption(password.encode())
        
        pem = self.private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=encryption_algorithm
        )
        
        with open(filename, 'wb') as f:
            f.write(pem)
        print(f"✓ Private key saved to {filename}")
    
    def save_public_key(self, filename):
        """
        Save public key to PEM file
        
        Args:
            filename (str): Path to save the public key
        """
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        
        pem = self.public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        
        with open(filename, 'wb') as f:
            f.write(pem)
        print(f"✓ Public key saved to {filename}")
    
    def load_private_key(self, filename, password=None):
        """
        Load private key from PEM file
        
        Args:
            filename (str): Path to the private key file
            password (str, optional): Password if key is encrypted
            
        Returns:
            Private key object
        """
        with open(filename, 'rb') as f:
            self.private_key = serialization.load_pem_private_key(
                f.read(),
                password=password.encode() if password else None,
                backend=default_backend()
            )
        print(f"✓ Private key loaded from {filename}")
        return self.private_key
    
    def load_public_key(self, filename):
        """
        Load public key from PEM file
        
        Args:
            filename (str): Path to the public key file
            
        Returns:
            Public key object
        """
        with open(filename, 'rb') as f:
            self.public_key = serialization.load_pem_public_key(
                f.read(),
                backend=default_backend()
            )
        print(f"✓ Public key loaded from {filename}")
        return self.public_key
    
    def encrypt_message(self, message, public_key=None):
        """
        Encrypt message using RSA public key with OAEP padding
        
        Args:
            message (str): Plain text message to encrypt
            public_key: RSA public key (uses self.public_key if None)
            
        Returns:
            bytes: Encrypted ciphertext
        """
        if public_key is None:
            public_key = self.public_key
        
        if isinstance(message, str):
            message = message.encode('utf-8')
        
        ciphertext = public_key.encrypt(
            message,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        print("✓ Message encrypted successfully")
        return ciphertext
    
    def decrypt_message(self, ciphertext, private_key=None):
        """
        Decrypt ciphertext using RSA private key
        
        Args:
            ciphertext (bytes): Encrypted message
            private_key: RSA private key (uses self.private_key if None)
            
        Returns:
            str: Decrypted plain text message
        """
        if private_key is None:
            private_key = self.private_key
        
        plaintext = private_key.decrypt(
            ciphertext,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        print("✓ Message decrypted successfully")
        return plaintext.decode('utf-8')
    
    def save_encrypted_message(self, ciphertext, filename):
        """
        Save encrypted message to file
        
        Args:
            ciphertext (bytes): Encrypted message
            filename (str): Path to save the encrypted message
        """
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        with open(filename, 'wb') as f:
            f.write(ciphertext)
        print(f"✓ Encrypted message saved to {filename}")
    
    def load_encrypted_message(self, filename):
        """
        Load encrypted message from file
        
        Args:
            filename (str): Path to encrypted message file
            
        Returns:
            bytes: Encrypted ciphertext
        """
        with open(filename, 'rb') as f:
            ciphertext = f.read()
        print(f"✓ Encrypted message loaded from {filename}")
        return ciphertext
