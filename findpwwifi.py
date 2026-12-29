import os
import subprocess
import re
import sys
import time

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def loading_screen(duration = 5):
    loading_str = "loading"
    animation = [".  ", ".. ", "...", "   "]
    end_time = time.time() + duration
    
    while time.time() < end_time:
        for frame in animation:
            sys.stdout.write(f"\r{loading_str}{frame}")
            sys.stdout.flush()
            time.sleep(0.5)

def wifi_password():
    clear()
    print()
    print("==== WIFI PASSWORD ====\n")
    
    wifi_name = input("Masukkan Nama WiFi: ")
    loading_screen(2)
    command = f'netsh wlan show profile name="{wifi_name}" key=clear'
    
    result = subprocess.run(command, capture_output=True, text=True, shell=True)
    output = result.stdout
    
    match = re.search(r"Key Content\s*:\s*(.*)", output)
    if match:
        password = match.group(1)
        print(f"\n\033[92m[Success]\033[0m '{wifi_name}': {password}")
    else:
        print(f"\n\033[91m[Password Not Found!]\033[0m")

    input("\nTekan Enter untuk kembali...")
    clear()

def daftar_wifi():
    loading_screen(2)
    clear()
    print("\n==== DAFTAR WIFI ====\n")
    command = 'netsh wlan show profiles'
    result = subprocess.run(command, capture_output=True, text=True, shell=True)
    output = result.stdout

    profiles = re.findall(r"All User Profile\s*:\s*(.*)", output)
    if profiles:
        for i, profile in enumerate(profiles, start=1):
            print(f"{i}. {profile.strip()}")
    else:
        print("Tidak ada profil WiFi yang ditemukan.")

    input("\nTekan Enter untuk kembali...\n")

def main_menu():
    while True:
    
        print("==== MENU UTAMA ====")
        print("1. Daftar Nama WIFI")
        print("2. WIFI Password")
        print("0. Keluar")
        
        pilihan = input("\n[Masukan Pilihan]─► ")
        
        clear()
        
        if pilihan == '1':
            daftar_wifi()
        elif pilihan == '2':
            wifi_password()
        elif pilihan == '0':
            break
        else:
            print("\nPilihan tidak valid!")
            input("\nTekan Enter untuk coba lagi...")
            clear()

if __name__ == "__main__":
    main_menu()