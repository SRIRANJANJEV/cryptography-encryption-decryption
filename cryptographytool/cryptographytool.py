from cryptography.fernet import Fernet
import base64
import hashlib
import getpass

class PasswordEncryptor:
    """A tool for encrypting and decrypting passwords using Fernet symmetric encryption."""
    
    def __init__(self):
        self.key = None
        self.cipher = None
    
    def generate_key(self):
        """Generate a new encryption key."""
        self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)
        return self.key
    
    def load_key(self, key):
        """Load an existing encryption key."""
        self.key = key
        self.cipher = Fernet(self.key)
    
    def create_key_from_password(self, master_password):
        """Create a key from a master password using key derivation."""
        # Use SHA256 to create a 32-byte key from the password
        password_bytes = master_password.encode()
        key = base64.urlsafe_b64encode(hashlib.sha256(password_bytes).digest())
        self.load_key(key)
        return key
    
    def encrypt_password(self, password):
        """Encrypt a password."""
        if not self.cipher:
            raise ValueError("No encryption key loaded. Generate or load a key first.")
        
        encrypted = self.cipher.encrypt(password.encode())
        return encrypted.decode()
    
    def decrypt_password(self, encrypted_password):
        """Decrypt a password."""
        if not self.cipher:
            raise ValueError("No encryption key loaded. Generate or load a key first.")
        
        try:
            decrypted = self.cipher.decrypt(encrypted_password.encode())
            return decrypted.decode()
        except Exception as e:
            return f"Decryption failed: {str(e)}"
    
    def save_key_to_file(self, filename="encryption.key"):
        """Save the encryption key to a file."""
        if not self.key:
            raise ValueError("No key to save. Generate a key first.")
        
        with open(filename, 'wb') as key_file:
            key_file.write(self.key)
        print(f"Key saved to {filename}")
    
    def load_key_from_file(self, filename="encryption.key"):
        """Load an encryption key from a file."""
        try:
            with open(filename, 'rb') as key_file:
                self.load_key(key_file.read())
            print(f"Key loaded from {filename}")
            return True
        except FileNotFoundError:
            print(f"Key file {filename} not found.")
            return False


def main():
    """Main function to run the password encryption tool."""
    encryptor = PasswordEncryptor()
    
    print("=" * 50)
    print("PASSWORD ENCRYPTION & DECRYPTION TOOL")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("1. Generate new encryption key")
        print("2. Create key from master password")
        print("3. Load key from file")
        print("4. Encrypt a password")
        print("5. Decrypt a password")
        print("6. Save key to file")
        print("7. Exit")
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == '1':
            key = encryptor.generate_key()
            print(f"\nNew key generated: {key.decode()}")
            print("⚠️  Save this key securely! You'll need it to decrypt passwords.")
        
        elif choice == '2':
            master_password = getpass.getpass("Enter master password: ")
            key = encryptor.create_key_from_password(master_password)
            print("\n✓ Key created from master password")
            print("⚠️  Remember this password - you'll need it to decrypt!")
        
        elif choice == '3':
            filename = input("Enter key file name (default: encryption.key): ").strip()
            if not filename:
                filename = "encryption.key"
            encryptor.load_key_from_file(filename)
        
        elif choice == '4':
            if not encryptor.cipher:
                print("\n❌ No key loaded. Please generate or load a key first.")
                continue
            
            password = getpass.getpass("Enter password to encrypt: ")
            encrypted = encryptor.encrypt_password(password)
            print(f"\n✓ Encrypted password: {encrypted}")
        
        elif choice == '5':
            if not encryptor.cipher:
                print("\n❌ No key loaded. Please generate or load a key first.")
                continue
            
            encrypted = input("Enter encrypted password: ").strip()
            decrypted = encryptor.decrypt_password(encrypted)
            print(f"\n✓ Decrypted password: {decrypted}")
        
        elif choice == '6':
            if not encryptor.key:
                print("\n❌ No key to save. Generate a key first.")
                continue
            
            filename = input("Enter filename to save key (default: encryption.key): ").strip()
            if not filename:
                filename = "encryption.key"
            encryptor.save_key_to_file(filename)
        
        elif choice == '7':
            print("\nGoodbye!")
            break
        
        else:
            print("\n❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()