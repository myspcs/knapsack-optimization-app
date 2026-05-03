import csv


def load_items(file_path):
    products = []

    with open(file_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            products.append({
                "name": row["name"],
                "price": int(float(row["price"]))
            })

    return products