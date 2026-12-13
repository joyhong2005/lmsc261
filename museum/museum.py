import requests

def format_and_print(data, min, max):
    art_data = data['data']
    
    for artwork in art_data:
        title = artwork['title']
        artist = artwork['artist_display']
        date = artwork['date_display']

        try:
            year = int(date[-4:])

            if min <= year <= max:
                print(f"{title} is by {artist} which was displayed on {date}\n")

        except ValueError:
            continue


search = input("Welcome to the Museum!!!!!!!!!! What would you like to search? ")
min_year = int(input("HIII ! What's the minimum year you'd like to search? "))
max_year = int(input("And! What's the maximum year you'd like to search? "))

headers = {
    "AIC-User-Agent": "museum-crawler (jhong11@berklee.edu)",
    "User-Agent": "museum-crawler (jhong11@berklee.edu)",
}

params = {
    'q': search,
    'fields': "title,artist_display,date_display"
}

response = requests.get(
    "https://api.artic.edu/api/v1/artworks/search",
    params=params,
    headers=headers
)

data = response.json()

format_and_print(data, min_year, max_year)
