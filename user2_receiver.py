"""
User 2 Receiver Application
Receives and decrypts messages from User 1 using RSA decryption
"""

import sys
import os

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from rsa_crypto import RSACrypto

def user2_receiver():
    """User2 receives and decrypts message from User1"""
    print("\n" + "=" * 70)
    print(" " * 18 + "USER 2 - RECEIVER APPLICATION")
    print("=" * 70)
    
    # Initialize RSA
    rsa = RSACrypto(key_size=2048)
    
    # Check if User2's keys exist, if not generate them
    if not os.path.exists('keys/user2_private.pem'):
        print("\n[STEP 1] Generating User2's RSA Key Pair...")
        print("-" * 70)
        rsa.generate_keys()
        rsa.save_private_key('keys/user2_private.pem')
        rsa.save_public_key('keys/user2_public.pem')
        
        print("\n" + "=" * 70)
        print(" " * 20 + "✓ KEY GENERATION COMPLETE!")
        print("=" * 70)
        print("\n📝 What's Next:")
        print("  1. Your public key has been generated")
        print("  2. Location: keys/user2_public.pem")
        print("  3. User1 can now send you encrypted messages")
        print("\n👉 Run 'python user1_sender.py' to send a message")
        print("=" * 70 + "\n")
        return
    else:
        print("\n[STEP 1] Loading User2's Existing Keys...")
        print("-" * 70)
        rsa.load_private_key('keys/user2_private.pem')
    
    # Check if encrypted message exists
    print("\n[STEP 2] Checking for Encrypted Messages...")
    print("-" * 70)
    if not os.path.exists('messages/encrypted_message.bin'):
        print("❌ No encrypted message found!")
        print("\nPossible reasons:")
        print("  • User1 hasn't sent a message yet")
        print("  • Message file was deleted")
        print("\n👉 Ask User1 to run 'python user1_sender.py'")
        return
    
    print("✓ Encrypted message file found")
    
    # Load message metadata if available
    if os.path.exists('messages/message_info.txt'):
        print("\n📄 Message Information:")
        with open('messages/message_info.txt', 'r') as f:
            for line in f:
                print(f"  {line.strip()}")
    
    # Load encrypted message
    print("\n[STEP 3] Loading Encrypted Message...")
    print("-" * 70)
    try:
        ciphertext = rsa.load_encrypted_message('messages/encrypted_message.bin')
        print(f"✓ Ciphertext (first 100 hex digits):")
        print(f"  {ciphertext.hex()[:100]}...")
        print(f"✓ Ciphertext Length: {len(ciphertext)} bytes")
    except Exception as e:
        print(f"❌ Failed to load message: {str(e)}")
        return
    
    # Decrypt message using User2's private key
    print("\n[STEP 4] Decrypting Message...")
    print("-" * 70)
    print("Using: RSA-2048 with OAEP padding")
    print("Private Key: User2's private key")
    
    try:
        decrypted_message = rsa.decrypt_message(ciphertext)
        
        print("\n" + "=" * 70)
        print(" " * 18 + "✓ MESSAGE DECRYPTED SUCCESSFULLY!")
        print("=" * 70)
        print("\n📩 Decrypted Message:")
        print("-" * 70)
        print(f"\n  {decrypted_message}\n")
        print("-" * 70)
        print(f"✓ Message Length: {len(decrypted_message)} characters")
        print(f"✓ Decryption: Successful")
        print(f"✓ Integrity: Verified")
        print("=" * 70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Decryption Failed!")
        print(f"Error: {str(e)}")
        print("\nPossible causes:")
        print("  • Wrong private key")
        print("  • Corrupted ciphertext")
        print("  • Message not intended for this user")

if __name__ == "__main__":
    try:
        user2_receiver()
    except KeyboardInterrupt:
        print("\n\n❌ Operation cancelled by user.")
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
