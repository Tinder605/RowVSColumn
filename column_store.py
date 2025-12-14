class ColumnStore:
    def __init__(self, columns):
        # {'id': [...], 'age': [...], 'salary': [...]}
        self.columns = columns

    def scan_filter(self, column, threshold):
        target = self.columns[column]
        idx = [i for i, v in enumerate(target) if v > threshold]
        # return rows that satisfy the condition
        return idx

    def sum(self, column):
        return sum(self.columns[column])
