# RSA-SECURE-MESSAGING-APPLICATION
```markdown
# 🔐 RSA Secure Messaging Application

A Python implementation of secure messaging using RSA-2048 encryption with OAEP padding and SHA-256 hashing.

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![Cryptography](https://img.shields.io/badge/Cryptography-Library-green.svg)](https://cryptography.io/)

---

## 📋 Overview

This application demonstrates secure communication between two users using asymmetric RSA encryption. Messages are encrypted with the recipient's public key and can only be decrypted with their private key, ensuring confidentiality and integrity.

## ✨ Features

- 🔑 RSA-2048 key generation
- 🔒 Message encryption using public key
- 🔓 Message decryption using private key
- 💾 Secure key storage in PEM format
- 🛡️ OAEP padding with SHA-256 for enhanced security
- 📝 Message metadata tracking

## 🛠️ Tech Stack

- **Language:** Python 3.x
- **Library:** `cryptography` (v41.0.0+)
- **Key Size:** 2048 bits
- **Padding:** OAEP with MGF1(SHA-256)
- **Hash:** SHA-256

## 📁 Project Structure

```
RSA-SECURE-MESSAGING-APPLICATION/
├── rsa_crypto.py          # Core RSA module
├── user1_sender.py        # Sender application
├── user2_receiver.py      # Receiver application
├── demo.py                # Automated demo
├── requirements.txt       # Dependencies
├── README.md              # Documentation
├── keys/                  # Generated keys (auto-created)
└── messages/              # Encrypted messages (auto-created)
```

## 🚀 Installation

### Prerequisites
- Python 3.x
- pip

### Setup

```
# Clone repository
git clone https://github.com/Yatendra-K-yadav/RSA-SECURE-MESSAGING-APPLICATION.git
cd RSA-SECURE-MESSAGING-APPLICATION

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## 💻 Usage

### Method 1: Step-by-Step

**1. Generate User2's keys:**
```
python user2_receiver.py
```

**2. User1 sends message:**
```
python user1_sender.py
```
Enter your message when prompted.

**3. User2 decrypts message:**
```
python user2_receiver.py
```

### Method 2: Automated Demo

```
python demo.py
```

## 🔒 Security Features

| Feature | Implementation | Benefit |
|---------|---------------|---------|
| **Key Size** | 2048 bits | Cryptographically secure |
| **Padding** | OAEP with MGF1 | Prevents attacks |
| **Hashing** | SHA-256 | Message integrity |
| **Key Storage** | PEM format | Industry standard |

## 📖 How It Works

```
User2: Generate Keys → Share Public Key
   ↓
User1: Load Public Key → Encrypt Message → Send
   ↓
User2: Receive Message → Decrypt with Private Key → Read
```

**Encryption:** `C = M^e mod n`  
**Decryption:** `M = C^d mod n`

## 🌍 Real-World Applications

- 📧 Secure email (PGP, S/MIME)
- 🌐 HTTPS/TLS certificates
- 💳 Online banking transactions
- ✍️ Digital signatures
- 🔐 VPN connections

## 🤝 Contributing

Contributions welcome! Feel free to open issues or submit pull requests.

## 📝 License

This project is for educational purposes.

## 👨‍💻 Author

**Yatendra K Yadav**

- GitHub: [@Yatendra-K-yadav](https://github.com/Yatendra-K-yadav)
- Repository: [RSA-SECURE-MESSAGING-APPLICATION](https://github.com/Yatendra-K-yadav/RSA-SECURE-MESSAGING-APPLICATION)

## 🙏 Acknowledgments

- [RSA Algorithm](https://en.wikipedia.org/wiki/RSA_(cryptosystem)) by Rivest, Shamir, Adleman
- [Python Cryptography Library](https://cryptography.io/)


- ✅ **Easy to read** - Clear sections with essential information only

Save this as `README.md` and push it to your repository!
