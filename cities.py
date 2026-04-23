import random
import threading

cities = [
"Berlin","Hamburg","Munich","Cologne","Frankfurt","Stuttgart","Düsseldorf","Dortmund","Essen","Leipzig",
"Bremen","Dresden","Hannover","Nuremberg","Bochum","Wuppertal","Bielefeld","Bonn","Münster","Karlsruhe",

"Paris","Marseille","Lyon","Toulouse","Nice","Nantes","Strasbourg","Montpellier","Bordeaux","Lille",

"Madrid","Barcelona","Valencia","Seville","Zaragoza","Malaga","Murcia","Palma","Bilbao","Alicante",

"Rome","Milan","Naples","Turin","Palermo","Genoa","Bologna","Florence","Venice","Verona",

"London","Manchester","Birmingham","Liverpool","Leeds","Glasgow","Sheffield","Bristol","Edinburgh","Leicester",

"Warsaw","Krakow","Lodz","Wroclaw","Poznan","Gdansk","Szczecin","Bydgoszcz","Lublin","Katowice",

"Kyiv","Kharkiv","Odesa","Dnipro","Zaporizhzhia","Lviv","Kryvyi Rih","Mykolaiv","Mariupol","Vinnytsia",

"Moscow","Saint Petersburg","Novosibirsk","Yekaterinburg","Kazan","Nizhny Novgorod","Chelyabinsk","Samara","Omsk","Rostov",

"New York","Los Angeles","Chicago","Houston","Phoenix","Philadelphia","San Antonio","San Diego","Dallas","San Jose",
"Austin","Jacksonville","Fort Worth","Columbus","Charlotte","San Francisco","Indianapolis","Seattle","Denver","Washington",

"Amsterdam","Rotterdam","The Hague","Utrecht","Eindhoven","Tilburg","Groningen","Almere","Breda","Nijmegen",

"Stockholm","Gothenburg","Malmo","Uppsala","Vasteras","Orebro","Linkoping","Helsingborg","Jonkoping","Norrkoping",

"Oslo","Bergen","Trondheim","Stavanger","Drammen","Fredrikstad","Kristiansand","Tromso",

"Copenhagen","Aarhus","Odense","Aalborg","Esbjerg",

"Helsinki","Espoo","Tampere","Vantaa","Oulu",

"Prague","Brno","Ostrava","Plzen","Liberec",

"Vienna","Graz","Linz","Salzburg","Innsbruck",

"Zurich","Geneva","Basel","Bern","Lausanne",

"Brussels","Antwerp","Ghent","Charleroi","Liege",

"Lisbon","Porto","Braga","Coimbra","Faro"
]

used = set()
last_letter = None
attempts = 3
user_city = None

def get_input():
    global user_city
    user_city = input("enter a city: ")

while True:

    user_city = None

    t = threading.Thread(target=get_input)
    t.start()
    t.join(30)

    if t.is_alive():
        print("time is up, you lost")
        exit()

    user_city = user_city.strip().capitalize()

    if user_city in used:
        attempts -= 1
        print(f"already used city. attempts left: {attempts}")

    elif user_city not in cities:
        attempts -= 1
        print(f"idk this city. attempts left: {attempts}")

    elif last_letter and not user_city.lower().startswith(last_letter):
        attempts -= 1
        print(f"wrong letter, must start with '{last_letter.upper()}' attempts left: {attempts}")

    else:
        used.add(user_city)
        last_letter = user_city[-1].lower()

        found = False
    possible = [city for city in cities if city.lower().startswith(last_letter) and city not in used]

    if possible:
        city = random.choice(possible)
        print("my turn:", city)
        used.add(city)
        last_letter = city[-1].lower()
    else:
        print("i lost")
        break

    if attempts == 0:
        print("you lost")
        break
