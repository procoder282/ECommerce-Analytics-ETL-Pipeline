from src.extract import fetch_products

data = fetch_products()

print(type(data))
print(len(data))
print(data[0].keys())