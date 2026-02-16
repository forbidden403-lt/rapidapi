import requests
import socket

# === MASUKKAN DATA DARI RAPIDAPI DI SINI ===
API_KEY  = "PASTE_KODE_AUTHORIZATION_ABANG_DI_SINI"
API_HOST = "viewdns-info.p.rapidapi.com"
# ===========================================

def run_intel():
    print("=== TOOL CEK SERVER ===")
    domain = input("Masukkan Domain Target (misal: target.com): ").strip()
    
    try:
        # Step 1: Cari IP dari Domain
        print(f"[*] Mencari IP untuk {domain}...")
        ip_address = socket.gethostbyname(domain)
        print(f"[+] IP Ditemukan: {ip_address}")

        # Step 2: Tanya ke RapidAPI
        url = "https://viewdns-info.p.rapidapi.com/reverseip/"
        querystring = {"host": ip_address, "output": "json"}
        headers = {
            "X-RapidAPI-Key": API_KEY,
            "X-RapidAPI-Host": API_HOST
        }

        print("[*] Menghubungi Database RapidAPI...")
        response = requests.get(url, headers=headers, params=querystring)
        data = response.json()

        # Step 3: Tampilkan Hasil
        res = data.get('response', {})
        domains = res.get('domains', [])
        
        print("\n" + "="*30)
        print(f"HASIL UNTUK IP: {ip_address}")
        print(f"TOTAL DOMAIN: {len(domains)}")
        print("="*30)

        for i, d in enumerate(domains, 1):
            name = d.get('name') if isinstance(d, dict) else d
            print(f"{i}. {name}")

    except Exception as e:
        print(f"[!] Error: {e}")

if __name__ == "__main__":
    run_intel()
