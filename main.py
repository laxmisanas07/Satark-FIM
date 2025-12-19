import os
import hashlib
import time
import json

# ==========================================
# 🚨 SATARK: FILE INTEGRITY MONITOR
# ==========================================

BASELINE_FILE = "baseline.txt"

def calculate_hash(file_path):
    """File ka SHA-256 Hash (Digital Fingerprint) nikalta hai"""
    sha256_hash = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            # File ko tukdon mein padhte hain taaki RAM na bhare
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except Exception as e:
        return None

def create_baseline(target_folder):
    """Files ke original hashes save karta hai"""
    print(f"\n📝 Creating Baseline for: {target_folder}")
    baseline = {}
    
    files_found = [f for f in os.listdir(target_folder) if os.path.isfile(os.path.join(target_folder, f))]
    
    for filename in files_found:
        if filename == "main.py" or filename == BASELINE_FILE:
            continue # Apne aap ko scan mat karo
            
        filepath = os.path.join(target_folder, filename)
        file_hash = calculate_hash(filepath)
        
        if file_hash:
            baseline[filepath] = file_hash
            print(f"✅ Hashed: {filename}")
    
    # Baseline file save karna
    with open(BASELINE_FILE, 'w') as f:
        json.dump(baseline, f)
    
    print(f"\n🎉 Baseline Created! Ab 'Monitor Mode' chalao.")

def monitor_files():
    """Abhi ki files ko Baseline se compare karta hai"""
    if not os.path.exists(BASELINE_FILE):
        print("❌ Pehle 'Option 1' chala ke Baseline banao!")
        return

    print("\n👀 Satark Mode ON: Scanning for changes...")
    
    # Purana baseline load karo
    with open(BASELINE_FILE, 'r') as f:
        baseline = json.load(f)
    
    # Abhi ke hashes check karo
    detected_changes = False
    
    for filepath, original_hash in baseline.items():
        if not os.path.exists(filepath):
            print(f"🚨 ALERT: File Gayab ho gayi! -> {filepath}")
            detected_changes = True
            continue
            
        current_hash = calculate_hash(filepath)
        
        if current_hash != original_hash:
            print(f"⚠️  ALERT: File Change hui hai (HACKED?) -> {filepath}")
            detected_changes = True
        else:
            # Sab sahi hai (Optional: print mat karo taaki clutter na ho)
            pass 
            
    if not detected_changes:
        print("✅ Sab Surakshit hai. Koi change nahi mila.")
    else:
        print("\n❌ SECURITY BREACH DETECTED!")

# ==========================================
# MAIN MENU
# ==========================================
def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"\n🚨 --- SATARK: FILE INTEGRITY MONITOR --- 🚨")
    print("1. Create Baseline (Files ka fingerprint lo)")
    print("2. Start Monitoring (Check karo koi badla toh nahi)")
    
    choice = input("\n👉 Option (1/2): ")
    
    # Jis folder mein script hai, wahin scan karega
    current_folder = os.getcwd() 

    if choice == '1':
        create_baseline(current_folder)
    elif choice == '2':
        monitor_files()
    else:
        print("Galat option.")

if __name__ == "__main__":
    main()