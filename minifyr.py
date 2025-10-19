#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import json
import random
import string
import time

# Renkler için
try:
    from colorama import init, Fore, Style
    init(autoreset=True)
except ImportError:
    class _C: 
        def __getattr__(self, name): return ''
    Fore = Style = _C()

DB_FILE = "minifyr_links.json"

# JSON database yükle
def load_db():
    if not os.path.exists(DB_FILE):
        return {}
    with open(DB_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

# JSON database kaydet
def save_db(db):
    with open(DB_FILE, "w") as f:
        json.dump(db, f, indent=4)

# Rastgele kısa link oluştur
def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

# Temizle ekran
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# Banner
def banner():
    print(Fore.CYAN + r"""
 __  __ _       _ _           
|  \/  (_) __ _(_) | ___  ___ 
| |\/| | |/ _` | | |/ _ \/ __|
| |  | | | (_| | | |  __/\__ \
|_|  |_|_|\__, |_|_|\___||___/
          |___/                
    """ + Style.RESET_ALL)
    print(Fore.YELLOW + "            Minifyr - Link Kısaltıcı\n" + Style.RESET_ALL)

# Fake progress bar
def progress_bar(duration=1.5, width=30, prefix=''):
    start = time.time()
    while True:
        elapsed = time.time() - start
        frac = min(1.0, elapsed / duration)
        filled = int(width * frac)
        bar = '[' + '#' * filled + '-' * (width - filled) + ']'
        pct = int(frac * 100)
        sys.stdout.write(f"\r{prefix} {bar} {pct}%")
        sys.stdout.flush()
        if frac >= 1.0: break
        time.sleep(0.05)
    print()

# Kısa link oluştur
def shorten_link(db):
    long_url = input(Fore.MAGENTA + "Uzun linki gir: " + Style.RESET_ALL).strip()
    if not long_url.startswith("http"):
        print(Fore.RED + "Hata: Geçerli bir URL gir!" + Style.RESET_ALL)
        time.sleep(1.5)
        return
    short_code = generate_short_code()
    while short_code in db:
        short_code = generate_short_code()
    db[short_code] = long_url
    save_db(db)
    print(Fore.GREEN + f"[+] Link kısaltıldı: https://minifyr.xyz/{short_code}" + Style.RESET_ALL)
    progress_bar(1.2, prefix="Kısaltılıyor")
    input("ENTER ile geri dön...")

# Kısa link çöz
def expand_link(db):
    code = input(Fore.MAGENTA + "Kısa link kodunu gir (ör: ab12CD): " + Style.RESET_ALL).strip()
    if code in db:
        print(Fore.GREEN + f"[+] Orijinal link: {db[code]}" + Style.RESET_ALL)
    else:
        print(Fore.RED + "[-] Böyle bir link yok!" + Style.RESET_ALL)
    input("ENTER ile geri dön...")

# Menü
def menu():
    db = load_db()
    while True:
        clear(); banner()
        print(Fore.CYAN + "1) Link Kısalt" + Style.RESET_ALL)
        print(Fore.CYAN + "2) Kısa Linki Çöz" + Style.RESET_ALL)
        print(Fore.CYAN + "3) Tüm Linkleri Göster" + Style.RESET_ALL)
        print(Fore.CYAN + "0) Çıkış" + Style.RESET_ALL)
        choice = input(Fore.YELLOW + "\nSeçimin: " + Style.RESET_ALL).strip()
        if choice == "1":
            shorten_link(db)
        elif choice == "2":
            expand_link(db)
        elif choice == "3":
            print(Fore.GREEN + "\nTüm Linkler:\n" + Style.RESET_ALL)
            for k,v in db.items():
                print(f"{k} -> {v}")
            input("\nENTER ile geri dön...")
        elif choice == "0":
            print(Fore.CYAN + "Çıkılıyor..." + Style.RESET_ALL)
            progress_bar(0.8, prefix="Bye")
            break
        else:
            print(Fore.RED + "Geçersiz seçim!" + Style.RESET_ALL)
            time.sleep(1.2)

if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print("\n" + Fore.CYAN + "Çıkıldı (CTRL+C)." + Style.RESET_ALL)
