"""
User 1 Sender Application
Encrypts and sends messages to User 2 using RSA encryption
"""

import sys
import os

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from rsa_crypto import RSACrypto
from datetime import datetime

def user1_sender():
    """User1 sends encrypted message to User2"""
    print("\n" + "=" * 70)
    print(" " * 20 + "USER 1 - SENDER APPLICATION")
    print("=" * 70)
    
    # Initialize RSA
    rsa = RSACrypto(key_size=2048)
    
    # Check if User1's keys exist, if not generate them
    if not os.path.exists('keys/user1_private.pem'):
        print("\n[STEP 1] Generating User1's RSA Key Pair...")
        print("-" * 70)
        rsa.generate_keys()
        rsa.save_private_key('keys/user1_private.pem')
        rsa.save_public_key('keys/user1_public.pem')
    else:
        print("\n[STEP 1] Loading User1's Existing Keys...")
        print("-" * 70)
        rsa.load_private_key('keys/user1_private.pem')
        rsa.load_public_key('keys/user1_public.pem')
    
    # Load User2's public key (for encryption)
    print("\n[STEP 2] Loading User2's Public Key...")
    print("-" * 70)
    if not os.path.exists('keys/user2_public.pem'):
        print("❌ ERROR: User2's public key not found!")
        print("Please run User2 application first to generate keys.")
        print("Command: python user2_receiver.py")
        return
    
    user2_public_key = rsa.load_public_key('keys/user2_public.pem')
    
    # Get message from user
    print("\n[STEP 3] Enter Your Message")
    print("-" * 70)
    message = input("Message to User2: ").strip()
    
    if not message:
        print("❌ ERROR: Message cannot be empty!")
        return
    
    print(f"\n✓ Original Message: '{message}'")
    print(f"✓ Message Length: {len(message)} characters")
    print(f"✓ Message Type: Text")
    
    # Encrypt message using User2's public key
    print("\n[STEP 4] Encrypting Message...")
    print("-" * 70)
    print("Using: RSA-2048 with OAEP padding")
    print("Hash Algorithm: SHA-256")
    
    try:
        ciphertext = rsa.encrypt_message(message, user2_public_key)
        print(f"\n✓ Ciphertext (first 100 hex digits):")
        print(f"  {ciphertext.hex()[:100]}...")
        print(f"✓ Ciphertext Length: {len(ciphertext)} bytes")
    except Exception as e:
        print(f"❌ Encryption failed: {str(e)}")
        return
    
    # Save encrypted message
    print("\n[STEP 5] Saving Encrypted Message...")
    print("-" * 70)
    try:
        rsa.save_encrypted_message(ciphertext, 'messages/encrypted_message.bin')
        
        # Save message metadata
        with open('messages/message_info.txt', 'w') as f:
            f.write(f"Sender: User1\n")
            f.write(f"Receiver: User2\n")
            f.write(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Message Length: {len(message)} characters\n")
            f.write(f"Ciphertext Length: {len(ciphertext)} bytes\n")
            f.write(f"Encryption: RSA-2048 with OAEP padding\n")
            f.write(f"Hash: SHA-256\n")
        
        print("✓ Message metadata saved to messages/message_info.txt")
    except Exception as e:
        print(f"❌ Save failed: {str(e)}")
        return
    
    # Success message
    print("\n" + "=" * 70)
    print(" " * 20 + "✓ MESSAGE SENT SUCCESSFULLY!")
    print("=" * 70)
    print("\n📩 Summary:")
    print(f"  • Message encrypted with User2's public key")
    print(f"  • Only User2 can decrypt this message using their private key")
    print(f"  • File location: messages/encrypted_message.bin")
    print(f"\n👉 Next Step: Run 'python user2_receiver.py' to decrypt")
    print("=" * 70 + "\n")

if __name__ == "__main__":
    try:
        user1_sender()
    except KeyboardInterrupt:
        print("\n\n❌ Operation cancelled by user.")
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
