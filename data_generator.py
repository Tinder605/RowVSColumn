# data_generator.py
import random

def generate_data(num_rows: int):
    """
    Generate mock employee data for row-store and column-store comparisons.

    Schema:
        id: int
        age: int (20–65)
        salary: int (300–2000) * 1000
        department: str ("Sales", "HR", "IT", "Finance")
    """

    departments = ["Sales", "HR", "IT", "Finance"]

    # ---------- Row Oriented Data（list of dict） ----------
    row_store = []
    for i in range(num_rows):
        row_store.append({
            "id": i,
            "age": random.randint(20, 65),
            "salary": random.randint(300, 2000) * 1000,
            "department": random.choice(departments)
        })

    # ---------- Column Oriented Data（dict of list） ----------
    column_store = {
        "id": [row["id"] for row in row_store],
        "age": [row["age"] for row in row_store],
        "salary": [row["salary"] for row in row_store],
        "department": [row["department"] for row in row_store]
    }

    return row_store, column_store


# Test the data generator
if __name__ == "__main__":
    rows = 10
    rs, cs = generate_data(rows)

    print("RowStore Example:")
    for r in rs[:3]:
        print(r)

    print("\nColumnStore Example:")
    for k, v in cs.items():
        print(k, v[:3])
