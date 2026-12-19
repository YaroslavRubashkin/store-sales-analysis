import os
import numpy as np
import matplotlib.pyplot as plt
from load_data import load_sales_data


def count_rows(data: list[dict]) -> int:
    return len(data)


def calculate_revenue_list(data: list[dict]) -> list[float]:
    return [row["price"] * row["quantity"] for row in data]


def total_and_avg_revenue(revenues: list[float]) -> tuple[float, float]:
    total = sum(revenues)
    avg = total / len(revenues) if revenues else 0.0
    return total, avg


def group_revenue(data: list[dict], key: str) -> dict[str, float]:
    grouped = {}
    for row in data:
        group_name = row[key]
        rev = row["price"] * row["quantity"]
        grouped[group_name] = grouped.get(group_name, 0.0) + rev
    return grouped


def find_top_group(grouped: dict[str, float]) -> tuple[str, float]:
    top_key = max(grouped, key=grouped.get)
    return top_key, grouped[top_key]


def save_answers(filepath: str, lines: list[str]) -> None:
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, mode="w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def run_numpy_analysis(data: list[dict], revenues: list[float]) -> None:
    print("\n--- Блок NumPy ---")
    values = np.array(revenues)
    print("Форма массива выручки (shape):", values.shape)
    print(f"Среднее: {values.mean():.2f}, Максимум: {values.max():.2f}")

    above_average = values[values > values.mean()]
    print("Заказов выше среднего:", len(above_average))

    table = np.array([[row["price"], row["quantity"]] for row in data])
    print("Форма таблицы [price, quantity]:", table.shape)
    print("Первые 3 строки и 2 столбца:\n", table[:3, :2])


def build_charts(data: list[dict], by_month: dict[str, float], by_category: dict[str, float], revenues: list[float]) -> None:
    os.makedirs("charts", exist_ok=True)

    # 1. Линейный график по месяцам
    months = sorted(by_month.keys())
    month_vals = [by_month[m] for m in months]
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(months, month_vals, marker="o", color="#2563eb", linewidth=2)
    ax.set_title("Динамика выручки по месяцам (2026)")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Выручка, руб.")
    plt.xticks(rotation=45)
    fig.savefig("charts/monthly_revenue.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 2. Столбчатая диаграмма по категориям (ось Y с нуля)
    cats = list(by_category.keys())
    cat_vals = [by_category[c] for c in cats]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(cats, cat_vals, color="#10b981")
    ax.set_ylim(bottom=0)
    ax.set_title("Выручка по категориям товаров")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Выручка, руб.")
    fig.savefig("charts/by_category.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 3. Гистограмма распределения выручки с заказа
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(revenues, bins=15, color="#f59e0b", edgecolor="black")
    ax.set_title("Распределение суммы заказа (выручки)")
    ax.set_xlabel("Выручка с заказа, руб.")
    ax.set_ylabel("Количество заказов")
    fig.savefig("charts/revenue_hist.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 4. Точечный график (scatter): цена vs количество
    prices = [row["price"] for row in data]
    quantities = [row["quantity"] for row in data]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(prices, quantities, alpha=0.7, color="#8b5cf6")
    ax.set_title("Зависимость количества товара от цены")
    ax.set_xlabel("Цена за единицу, руб.")
    ax.set_ylabel("Количество, шт.")
    fig.savefig("charts/price_vs_quantity.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    print("\nВсе 4 графика успешно сохранены в папку charts/!")


def main():
    data = load_sales_data("data/source.csv")
    revenues = calculate_revenue_list(data)
    total_rev, avg_rev = total_and_avg_revenue(revenues)

    by_category = group_revenue(data, "category")
    top_cat, top_cat_val = find_top_group(by_category)

    by_month = group_revenue(data, "month")
    by_city = group_revenue(data, "city")

    report_lines = [
        f"Строк в файле: {count_rows(data)}",
        f"Общая выручка: {total_rev:,.2f} руб.".replace(",", " "),
        f"Самая доходная категория: {top_cat} ({top_cat_val:,.2f} руб.)".replace(",", " "),
        f"Выручка в январе (2026-01): {by_month.get('2026-01', 0):,.2f} руб.".replace(",", " "),
        f"Выручка в декабре (2026-12): {by_month.get('2026-12', 0):,.2f} руб.".replace(",", " "),
        f"Сравнение городов — Москва: {by_city.get('Москва', 0):,.2f} руб. vs Ростов-на-Дону: {by_city.get('Ростов-на-Дону', 0):,.2f} руб.".replace(",", " "),
        f"Средний чек (выручка на заказ): {avg_rev:,.2f} руб.".replace(",", " "),
    ]

    for line in report_lines:
        print(line)

    save_answers("results/answers.txt", report_lines)
    run_numpy_analysis(data, revenues)
    build_charts(data, by_month, by_category, revenues)


if __name__ == "__main__":
    main()

