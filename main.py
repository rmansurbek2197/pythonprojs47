from cryptography.fernet import Fernet
import os
import base64

def generate_key():
    key = Fernet.generate_key()
    return key

def encrypt_file(key, filename):
    f = Fernet(key)
    with open(filename, 'rb') as file:
        file_data = file.read()
    encrypted_data = f.encrypt(file_data)
    with open(filename, 'wb') as file:
        file.write(encrypted_data)

def decrypt_file(key, filename):
    f = Fernet(key)
    with open(filename, 'rb') as file:
        encrypted_data = file.read()
    decrypted_data = f.decrypt(encrypted_data)
    with open(filename, 'wb') as file:
        file.write(decrypted_data)

def main():
    key = generate_key()
    filename = 'test.txt'
    encrypt_file(key, filename)
    decrypt_file(key, filename)

def create_directory():
    directory = 'encrypted_files'
    if not os.path.exists(directory):
        os.makedirs(directory)

def list_files():
    directory = 'encrypted_files'
    for filename in os.listdir(directory):
        print(filename)

def add_file_to_directory(filename):
    directory = 'encrypted_files'
    if not os.path.exists(os.path.join(directory, filename)):
        os.rename(filename, os.path.join(directory, filename))

def remove_file_from_directory(filename):
    directory = 'encrypted_files'
    if os.path.exists(os.path.join(directory, filename)):
        os.remove(os.path.join(directory, filename))

def main_menu():
    while True:
        print('1. Generate key')
        print('2. Encrypt file')
        print('3. Decrypt file')
        print('4. Create directory')
        print('5. List files')
        print('6. Add file to directory')
        print('7. Remove file from directory')
        print('8. Exit')
        choice = input('Enter your choice: ')
        if choice == '1':
            key = generate_key()
            print(key)
        elif choice == '2':
            filename = input('Enter filename: ')
            key = input('Enter key: ')
            encrypt_file(key, filename)
        elif choice == '3':
            filename = input('Enter filename: ')
            key = input('Enter key: ')
            decrypt_file(key, filename)
        elif choice == '4':
            create_directory()
        elif choice == '5':
            list_files()
        elif choice == '6':
            filename = input('Enter filename: ')
            add_file_to_directory(filename)
        elif choice == '7':
            filename = input('Enter filename: ')
            remove_file_from_directory(filename)
        elif choice == '8':
            break
        else:
            print('Invalid choice')

create_directory()
main_menu()