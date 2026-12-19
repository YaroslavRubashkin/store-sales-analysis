import csv


def load_sales_data(filepath: str) -> list[dict]:
    """Читает CSV-файл и возвращает список словарей с типизированными полями."""
    records = []
    with open(filepath, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            records.append({
                "date": row["date"],
                "month": row["date"][:7],  # формат YYYY-MM
                "city": row["city"],
                "category": row["category"],
                "price": float(row["price"]),
                "quantity": int(row["quantity"]),
            })
    return records


if __name__ == "__main__":
    data = load_sales_data("data/source.csv")
    print(f"Успешно загружено строк: {len(data)}")
    print("Пример первой записи:", data[0])
