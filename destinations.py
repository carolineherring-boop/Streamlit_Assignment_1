"""Curated cost data for each destination.

All prices are approximate, in US dollars, for a mid-range traveler:
- flight: round-trip economy flight from New York City
- hotel_per_night: a mid-range hotel or private rental for one night
- food_per_day: three meals a day
- activities_per_day: tours, museums, transport, and other daily costs
- best_months: months (1 = January ... 12 = December) with the best weather
- vibes: the kinds of trip the destination is good for

- image / photo_credit: a photo of the destination from Wikimedia Commons
  (see images/CREDITS.md for full license details)

These are planning estimates, not live prices. In the final version this data
will live in a Supabase `destinations` table.
"""

DESTINATIONS = [
    {"name": "Cancún", "country": "Mexico", "flight": 450, "hotel_per_night": 140, "food_per_day": 50, "activities_per_day": 45, "best_months": [12, 1, 2, 3, 4], "vibes": ["Beach", "Relaxation"], "image": "images/cancun.jpg", "photo_credit": "dronepicr, CC BY 2.0"},
    {"name": "Mexico City", "country": "Mexico", "flight": 400, "hotel_per_night": 90, "food_per_day": 35, "activities_per_day": 30, "best_months": [3, 4, 5, 10, 11], "vibes": ["City", "Food", "Culture"], "image": "images/mexico-city.jpg", "photo_credit": "Daniel Case, CC BY-SA 3.0"},
    {"name": "San Juan", "country": "Puerto Rico", "flight": 350, "hotel_per_night": 170, "food_per_day": 60, "activities_per_day": 40, "best_months": [12, 1, 2, 3, 4], "vibes": ["Beach", "Culture"], "image": "images/san-juan.jpg", "photo_credit": "Farragutful, CC BY-SA 3.0"},
    {"name": "Montreal", "country": "Canada", "flight": 300, "hotel_per_night": 150, "food_per_day": 60, "activities_per_day": 35, "best_months": [6, 7, 8, 9], "vibes": ["City", "Food"], "image": "images/montreal.jpg", "photo_credit": "Shawn M. Kent, CC BY-SA 4.0"},
    {"name": "Miami", "country": "USA", "flight": 250, "hotel_per_night": 220, "food_per_day": 75, "activities_per_day": 50, "best_months": [12, 1, 2, 3, 4], "vibes": ["Beach", "Nightlife"], "image": "images/miami.jpg", "photo_credit": "Wilfredo Rodríguez (Wilfredor), CC0"},
    {"name": "New Orleans", "country": "USA", "flight": 300, "hotel_per_night": 170, "food_per_day": 65, "activities_per_day": 40, "best_months": [2, 3, 4, 10, 11], "vibes": ["Food", "Nightlife", "Culture"], "image": "images/new-orleans.jpg", "photo_credit": "George Bannister, CC BY 2.0"},
    {"name": "Denver", "country": "USA", "flight": 320, "hotel_per_night": 160, "food_per_day": 60, "activities_per_day": 45, "best_months": [6, 7, 8, 9], "vibes": ["Nature", "Adventure"], "image": "images/denver.jpg", "photo_credit": "Quintin Soloviev, CC BY 4.0"},
    {"name": "San Francisco", "country": "USA", "flight": 400, "hotel_per_night": 250, "food_per_day": 80, "activities_per_day": 50, "best_months": [9, 10], "vibes": ["City", "Food"], "image": "images/san-francisco.jpg", "photo_credit": "Craig Howell from San Carlos, CA, USA, CC BY 2.0"},
    {"name": "Honolulu", "country": "USA", "flight": 800, "hotel_per_night": 260, "food_per_day": 80, "activities_per_day": 60, "best_months": [4, 5, 9, 10], "vibes": ["Beach", "Nature", "Relaxation"], "image": "images/honolulu.jpg", "photo_credit": "Farragutful, CC BY-SA 4.0"},
    {"name": "Punta Cana", "country": "Dominican Republic", "flight": 450, "hotel_per_night": 160, "food_per_day": 55, "activities_per_day": 40, "best_months": [12, 1, 2, 3, 4], "vibes": ["Beach", "Relaxation"], "image": "images/punta-cana.jpg", "photo_credit": "CT Cooper, Public domain"},
    {"name": "San José", "country": "Costa Rica", "flight": 550, "hotel_per_night": 100, "food_per_day": 35, "activities_per_day": 50, "best_months": [12, 1, 2, 3, 4], "vibes": ["Nature", "Adventure"], "image": "images/san-jose.jpg", "photo_credit": "Bogdan Migulski, CC BY 2.0"},
    {"name": "Cartagena", "country": "Colombia", "flight": 500, "hotel_per_night": 110, "food_per_day": 35, "activities_per_day": 35, "best_months": [12, 1, 2, 3], "vibes": ["Beach", "Culture"], "image": "images/cartagena.jpg", "photo_credit": "CONOCER (Wikivoyage), Public domain"},
    {"name": "Lima", "country": "Peru", "flight": 700, "hotel_per_night": 85, "food_per_day": 35, "activities_per_day": 40, "best_months": [5, 6, 7, 8, 9], "vibes": ["Food", "Culture", "Adventure"], "image": "images/lima.jpg", "photo_credit": "David Felipe Ruiz Hoyos, CC BY-SA 4.0"},
    {"name": "Buenos Aires", "country": "Argentina", "flight": 1000, "hotel_per_night": 80, "food_per_day": 35, "activities_per_day": 30, "best_months": [3, 4, 5, 9, 10, 11], "vibes": ["City", "Food", "Nightlife"], "image": "images/buenos-aires.jpg", "photo_credit": "Deensel, CC BY 2.0"},
    {"name": "Reykjavík", "country": "Iceland", "flight": 550, "hotel_per_night": 200, "food_per_day": 80, "activities_per_day": 70, "best_months": [6, 7, 8], "vibes": ["Nature", "Adventure"], "image": "images/reykjavik.jpg", "photo_credit": "Olga Ernst, CC BY-SA 4.0"},
    {"name": "London", "country": "United Kingdom", "flight": 700, "hotel_per_night": 220, "food_per_day": 70, "activities_per_day": 50, "best_months": [5, 6, 7, 8, 9], "vibes": ["City", "Culture"], "image": "images/london.jpg", "photo_credit": "Ilya Grigorik, CC BY-SA 3.0"},
    {"name": "Paris", "country": "France", "flight": 750, "hotel_per_night": 210, "food_per_day": 75, "activities_per_day": 50, "best_months": [4, 5, 6, 9, 10], "vibes": ["City", "Food", "Culture"], "image": "images/paris.jpg", "photo_credit": "Yann Caradec from Paris, France, CC BY-SA 2.0"},
    {"name": "Barcelona", "country": "Spain", "flight": 750, "hotel_per_night": 160, "food_per_day": 55, "activities_per_day": 40, "best_months": [5, 6, 9, 10], "vibes": ["Beach", "City", "Nightlife"], "image": "images/barcelona.jpg", "photo_credit": "M McBey, CC BY 2.0"},
    {"name": "Lisbon", "country": "Portugal", "flight": 650, "hotel_per_night": 130, "food_per_day": 45, "activities_per_day": 35, "best_months": [4, 5, 6, 9, 10], "vibes": ["City", "Food", "Culture"], "image": "images/lisbon.jpg", "photo_credit": "Deensel, CC BY 2.0"},
    {"name": "Rome", "country": "Italy", "flight": 800, "hotel_per_night": 170, "food_per_day": 60, "activities_per_day": 45, "best_months": [4, 5, 6, 9, 10], "vibes": ["City", "Food", "Culture"], "image": "images/rome.jpg", "photo_credit": "FeaturedPics, CC BY-SA 4.0"},
    {"name": "Athens", "country": "Greece", "flight": 850, "hotel_per_night": 120, "food_per_day": 45, "activities_per_day": 40, "best_months": [4, 5, 6, 9, 10], "vibes": ["Beach", "Culture"], "image": "images/athens.jpg", "photo_credit": "Andrew Parlette, CC BY 4.0"},
    {"name": "Prague", "country": "Czech Republic", "flight": 800, "hotel_per_night": 100, "food_per_day": 40, "activities_per_day": 30, "best_months": [5, 6, 9], "vibes": ["City", "Culture", "Nightlife"], "image": "images/prague.jpg", "photo_credit": "Moyan Brenn from Italy, CC BY 2.0"},
    {"name": "Marrakech", "country": "Morocco", "flight": 850, "hotel_per_night": 80, "food_per_day": 30, "activities_per_day": 35, "best_months": [3, 4, 5, 10, 11], "vibes": ["Culture", "Adventure"], "image": "images/marrakech.jpg", "photo_credit": "YoTuT from United States, CC BY 2.0"},
    {"name": "Tokyo", "country": "Japan", "flight": 1300, "hotel_per_night": 160, "food_per_day": 50, "activities_per_day": 45, "best_months": [3, 4, 10, 11], "vibes": ["City", "Food", "Culture"], "image": "images/tokyo.jpg", "photo_credit": "Morio, CC BY-SA 3.0"},
    {"name": "Bangkok", "country": "Thailand", "flight": 1200, "hotel_per_night": 60, "food_per_day": 25, "activities_per_day": 30, "best_months": [11, 12, 1, 2], "vibes": ["City", "Food", "Nightlife"], "image": "images/bangkok.jpg", "photo_credit": "Ninara from Helsinki, Finland, CC BY 2.0"},
    {"name": "Bali", "country": "Indonesia", "flight": 1400, "hotel_per_night": 70, "food_per_day": 25, "activities_per_day": 35, "best_months": [5, 6, 7, 8, 9], "vibes": ["Beach", "Nature", "Relaxation"], "image": "images/bali.jpg", "photo_credit": "Philip Nalangan, CC BY 4.0"},
]

VIBES = sorted({vibe for destination in DESTINATIONS for vibe in destination["vibes"]})
