from api import fetch_cat_data
from stats import calculate_stats

def extract_range(value):
    low, high = value.split(' - ')
    return int(low), int(high)

cats = fetch_cat_data()

weights = []
lifespans = []

for cat in cats:
    if 'weight' in cat and 'metric' in cat['weight']:
        low, high = extract_range(cat['weight']['metric'])
        weights.append((low + high) / 2)

    if 'life_span' in cat:
        low, high = extract_range(cat['life_span'])
        lifespans.append((low + high) / 2)

print("Weight Stats (kg):", calculate_stats(weights))
print("Lifespan Stats (years):", calculate_stats(lifespans))
