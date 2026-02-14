import requests

def ambil_berita():
    print("--- Kizz-Dev News Fetcher ---")
    url = "https://raw.githubusercontent.com/atilsamancioglu/K21-JSONDataSet/master/crypto.json"
    
    try:
        response = requests.get(url, timeout=10)
        # Cek apakah koneksi berhasil (status 200)
        if response.status_code == 200:
            data = response.json()
            for info in data[:5]: # Ambil 5 data teratas
                print(f"📌 Mata Uang: {info.get('currency')}")
                print(f"💰 Harga: {info.get('price')}")
                print("-" * 20)
        else:
            print(f"Gagal mengambil data. Kode status: {response.status_code}")
            
    except Exception as e:
        print(f"Waduh, ada gangguan koneksi: {e}")

if __name__ == "__main__":
    ambil_berita()

