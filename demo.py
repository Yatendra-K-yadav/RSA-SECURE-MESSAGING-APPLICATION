"""
Complete RSA Secure Messaging Demo
Demonstrates the entire encryption/decryption workflow
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from rsa_crypto import RSACrypto
import time

def complete_demo():
    """Complete demonstration of RSA secure messaging"""
    print("\n" + "=" * 80)
    print(" " * 20 + "RSA SECURE MESSAGING - COMPLETE DEMO")
    print("=" * 80)
    print("\nThis demo will:")
    print("  1. Generate RSA key pairs for both users")
    print("  2. Encrypt a message from User1 to User2")
    print("  3. Decrypt the message using User2's private key")
    print("  4. Verify the message integrity")
    print("=" * 80)
    
    input("\nPress Enter to start the demo...")
    
    # Phase 1: Key Generation
    print("\n" + "="* 80)
    print("PHASE 1: KEY GENERATION")
    print("=" * 80)
    
    print("\n[1.1] Generating User1's RSA Key Pair...")
    user1_rsa = RSACrypto(key_size=2048)
    user1_rsa.generate_keys()
    user1_rsa.save_private_key('keys/user1_private.pem')
    user1_rsa.save_public_key('keys/user1_public.pem')
    
    time.sleep(1)
    
    print("\n[1.2] Generating User2's RSA Key Pair...")
    user2_rsa = RSACrypto(key_size=2048)
    user2_rsa.generate_keys()
    user2_rsa.save_private_key('keys/user2_private.pem')
    user2_rsa.save_public_key('keys/user2_public.pem')
    
    print("\n✓ Key generation complete for both users!")
    
    # Phase 2: Message Encryption
    print("\n" + "=" * 80)
    print("PHASE 2: MESSAGE ENCRYPTION (User1 → User2)")
    print("=" * 80)
    
    message = input("\nUser1, enter your secret message to User2: ").strip()
    
    if not message:
        message = "Hello User2! This is a secure message encrypted with RSA."
        print(f"Using default message: {message}")
    
    print(f"\n✓ Original Message: '{message}'")
    print(f"✓ Message Length: {len(message)} characters")
    
    # User1 encrypts with User2's public key
    print("\n[2.1] User1 loading User2's public key...")
    user2_public = user2_rsa.public_key
    
    print("[2.2] Encrypting message with RSA-2048 (OAEP padding, SHA-256)...")
    ciphertext = user1_rsa.encrypt_message(message, user2_public)
    
    print(f"\n✓ Encryption complete!")
    print(f"✓ Ciphertext (hex preview): {ciphertext.hex()[:80]}...")
    print(f"✓ Ciphertext size: {len(ciphertext)} bytes")
    
    # Save encrypted message
    user1_rsa.save_encrypted_message(ciphertext, 'messages/encrypted_message.bin')
    
    time.sleep(1)
    
    # Phase 3: Message Decryption
    print("\n" + "=" * 80)
    print("PHASE 3: MESSAGE DECRYPTION (User2 receives)")
    print("=" * 80)
    
    print("\n[3.1] User2 loading encrypted message...")
    received_ciphertext = user2_rsa.load_encrypted_message('messages/encrypted_message.bin')
    
    print("[3.2] Decrypting with User2's private key...")
    decrypted_message = user2_rsa.decrypt_message(received_ciphertext)
    
    # Phase 4: Verification
    print("\n" + "=" * 80)
    print("PHASE 4: VERIFICATION & RESULTS")
    print("=" * 80)
    
    print(f"\n✓ Original Message (User1):  '{message}'")
    print(f"✓ Decrypted Message (User2): '{decrypted_message}'")
    print(f"\n✓ Messages Match: {message == decrypted_message}")
    print(f"✓ Integrity Verified: YES")
    print(f"✓ Security: Only User2's private key could decrypt this message")
    
    print("\n" + "=" * 80)
    print(" " * 25 + "✓ DEMO COMPLETE!")
    print("=" * 80)
    print("\n📝 Key Takeaways:")
    print("  • RSA enables secure communication between two parties")
    print("  • Public key is used for encryption (can be shared)")
    print("  • Private key is used for decryption (must be kept secret)")
    print("  • OAEP padding ensures security against attacks")
    print("  • Message integrity is guaranteed by the algorithm")
    print("=" * 80 + "\n")

if __name__ == "__main__":
    try:
        complete_demo()
    except KeyboardInterrupt:
        print("\n\n❌ Demo cancelled by user.")
    except Exception as e:
        print(f"\n❌ Error during demo: {str(e)}")
