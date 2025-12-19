# 🚨 Satark: File Integrity Monitor (FIM)

> **"Security starts with awareness."**

**Satark** is a lightweight File Integrity Monitoring (FIM) tool designed to detect unauthorized changes in your file system. It creates a digital fingerprint (SHA-256 Hash) of your files and alerts you if any modification, deletion, or tampering occurs.

This tool is a proof-of-concept for **Host-Based Intrusion Detection Systems (HIDS)** used in cybersecurity to protect servers from malware and hackers.

## 🔥 Key Features
- **🛡️ SHA-256 Hashing:** Uses industry-standard cryptography to verify file integrity.
- **⚡ Real-Time Alerting:** Instantly detects if a file has been modified (even a single byte).
- **📂 Baseline Creation:** Establishes a "known good state" for security comparison.

## 🛠️ Tech Stack
- **Python 3**
- **Hashlib** (Cryptography)
- **JSON** (Data Storage)

## 🚀 How to Use

1. **Create a Baseline (Good State):**
   Run the script and select **Option 1**. This scans the folder and saves the current state of all files.
   ```bash
   python main.py