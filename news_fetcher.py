import requests

def ambil_berita():
    print("--- Kizz-Dev News Fetcher ---")
    # Mengambil berita singkat dari API publik
    url = "https://raddythebrand.github.io/apex-api/news.json"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        for item in data[:5]: # Ambil 5 berita terbaru
            print(f"\n📌 Judul: {item['title']}")
            print(f"🔗 Link: {item['link']}")
    except Exception as e:
        print(f"Waduh, ada error: {e}")

if __name__ == "__main__":
    ambil_berita()

