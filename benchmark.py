# benchmark.py
from data_generator import generate_data
from row_store import RowStore
from column_store import ColumnStore
from datetime import datetime
import time
import argparse
import os

class Benchmark:
    def __init__(self, rows):
        self.rows = rows
        self.rs_data, self.cs_data = generate_data(rows)
        self.row_db = RowStore(self.rs_data)
        self.col_db = ColumnStore(self.cs_data)

    def save_benchmark_results(self, filename, result):
        # Save the benchmark results to a text file
        template =  [
            "=== Benchmark Result ===",
            f"Query: {result['query']}",
            "",
            f"[RowStore]    SUM = {result['row_sum']}, Time = {result['row_store_time']:.6f} sec",
            f"[ColumnStore] SUM = {result['column_sum']}, Time = {result['column_store_time']:.6f} sec",
            "",
            f"ColumnStore is {result['row_store_time']/result['column_store_time']:.2f}x faster",
            f"Rows: {result['rows']}",
            "========================"
        ]

        # find file directory
        directory = os.path.dirname(filename)

        # if directory does not exist, create it
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)

        with open(filename, "w", encoding="utf-8") as f:
            f.write("\n".join(template))

        print(f"Results saved to {filename}")

    def benchmark_sum_salary(self):
        # RowStore
        t1 = time.time()
        row_sum = self.row_db.sum("salary")
        t2 = time.time()

        # ColumnStore
        t3 = time.time()
        col_sum = self.col_db.sum("salary")
        t4 = time.time()

        print("RowStore:", row_sum, f"{t2 - t1:.6f} sec")
        print("ColumnStore:", col_sum, f"{t4 - t3:.6f} sec")
        return {
            "query": "SUM(salary)",
            "rows": self.rows,
            "row_sum": row_sum,
            "row_store_time": t2 - t1,
            "column_sum": col_sum,
            "column_store_time": t4 - t3
        }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=int, default=100000)
    args = parser.parse_args()
    benchmark = Benchmark(args.rows)
    result = benchmark.benchmark_sum_salary()
    benchmark.save_benchmark_results(f"./results/benchmark_result_{datetime.now().strftime("%y%m%d%H%M%S")}.txt", result)
