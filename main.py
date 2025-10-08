
# Debut dslr - 08/10/2025 11h - 18h
# Sera finis - 09/10/2025 18h = 15h global

# a voir le sys arg
# faire dataclass ou type en tous cas
import csv
import math
from collections.abc import Callable
import pandas as pd

class Describe():

    def __init__(self):
        # self.nb_lines = 0
        self.nb_feature: int = 0
        self.columns: list = []
        self.indicators: dict[str, Callable[[int], int]] = {}
        self.nb_indicators: int = 0

    # -------------------------------
    # |       STATIC METHODS        |
    # -------------------------------

    # @staticmethod
    # def is_even(n: int) -> bool:
    #     return (n % 2 == 0)

    @staticmethod
    def is_numeric(s) -> bool:
        try:
            float(s)
            return True
        except (ValueError, TypeError):
            return False

    @staticmethod
    def _read_csv(path_file: str) -> pd.DataFrame:
        df = pd.read_csv(path_file, encoding="utf-8")
        if df.empty:
            raise ValueError("The CSV file is empty.")
        return df

    @staticmethod
    def _filter_numeric_columns(df: pd.DataFrame) -> pd.DataFrame:
        first_row = df.iloc[0]
        numeric_cols = [
            col for col, val in first_row.items()
            if pd.notna(val) and Describe.is_numeric(val)
        ]
        return df[numeric_cols].astype(float)

    @staticmethod
    def load_data(path_file: str) -> tuple[list[str], list[list[float]]]:
        try:
            df = Describe._read_csv(path_file)
            df_numeric = Describe._filter_numeric_columns(df)
            headers = list(df_numeric.columns)
            columns = [df_numeric[col].tolist() for col in headers]
            return headers, columns

        except FileNotFoundError:
            raise KeyError("File not found: " + path_file)
        except Exception as e:
            raise KeyError(f"Error loading file: {e}")

    # @staticmethod
    # def load_data(path_file: str):
    #     try:
    #         with open(path_file, 'r', encoding="utf-8") as csvfile:
    #             reader = csv.reader(csvfile, delimiter=",")
    #             data = list(reader)

    #             if not data or len(data) < 2:
    #                 raise ValueError("The CSV file is empty or doesn't contain any data.")
                
    #             headers = data[0]
    #             rows = data[1:]
    #             columns = list(zip(*rows))

    #             numeric_cols_indices = [i for i, col in enumerate(columns) if col and Describe.is_numeric(col[0])]
    #             filtered_headers = [headers[i] for i in numeric_cols_indices]
    #             filtered_columns = [
    #                 tuple(float(val) for val in columns[i])
    #                 for i in numeric_cols_indices
    #             ]
                
    #             return filtered_headers, filtered_columns
            
    #     except FileNotFoundError:
    #         raise KeyError("File not found: " + path_file)
    #     except Exception as e:
    #         raise KeyError(f"Error loading file: {e}")

    # ------------------------
    # |       SETTERS        |
    # ------------------------

    def set_indicators(self) -> None:
        self.indicators = {
            "Count": self.ft_count,
            "Mean": self.ft_mean,
            "Std": self.ft_std,
            "Min": self.ft_min,
            "25%": self.ft_quarter_1,
            "50%": self.ft_quarter_2,
            "75%": self.ft_quarter_3,
            "Max": self.ft_max
        }

    def set_nb_indicators(self) -> None:
        self.nb_indicators = len(self.indicators)

    def set_columns(self, columns: list) -> None:
        self.columns = columns

    def set_nb_features(self, nb_features: int) -> None:
        self.nb_features = nb_features

    # ---------------------
    # |       MAIN        |
    # ---------------------

    def main(self):
        self.set_indicators()
        self.set_nb_indicators()
        path_dataset = "./datasets/dataset_train.csv"
        headers, columns = Describe.load_data(path_dataset)
        self.set_nb_features(len(headers))
        self.set_columns(columns)
        self.ft_describe()

    def ft_describe(self) -> None:
        for name, func in self.indicators.items():
            print(name + ': ', end='')
            for index in range(self.nb_features):
                result = func(index)
                print(f"{str(result)}, ", end='')
            print()

    # --------------------------
    # |       FUNCTIONS        |
    # --------------------------

    def ft_count(self, index_feature: int) -> int:
        return len(self.columns[index_feature])

    def ft_mean(self, index_feature: int) -> float:
        return sum(self.columns[index_feature]) / self.ft_count(index_feature)

    def ft_std(self, index_feature: int) -> float:
        length = self.ft_count(index_feature)
        mean = self.ft_mean(index_feature)
        resultat = 0
        for i in range(length):
            x = self.columns[index_feature][i]
            resultat += (x - mean) ** 2
        return math.sqrt((1 / (length - 1)) * resultat)

    def ft_min(self, index_feature: int) -> float:
        min = float('inf')
        for col in self.columns[index_feature]:
            if col < min:
                min = col
        return min

    def ft_max(self, index_feature: int) -> float:
        max = float('-inf')
        for col in self.columns[index_feature]:
            if col > max:
                max = col
        return max

    def ft_quarter_1(self, index_feature: int) -> int:
        sorted_list = sorted(self.columns[index_feature])
        pos = math.ceil(1 * (self.ft_count(index_feature) + 1) / 4)
        return sorted_list[pos]

    def ft_quarter_2(self, index_feature: int) -> int:
        sorted_list = sorted(self.columns[index_feature])
        pos = math.ceil(2 * (self.ft_count(index_feature) + 1) / 4)
        return sorted_list[pos]

    def ft_quarter_3(self, index_feature: int) -> int:
        sorted_list = sorted(self.columns[index_feature])
        pos = math.ceil(3 * (self.ft_count(index_feature) + 1) / 4)
        return sorted_list[pos]

if __name__ == "__main__":
    describe = Describe()
    describe.main()