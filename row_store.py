class RowStore:
    def __init__(self, rows):
        self.rows = rows  # [{'id': 1, 'age': 30, 'salary': 500}, ...]

    def scan_filter(self, column, threshold):
        return [r for r in self.rows if r[column] > threshold]

    def sum(self, column):
        return sum(r[column] for r in self.rows)
