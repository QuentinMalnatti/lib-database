from abc import ABC, abstractmethod
import pandas as pd


class AbstractDbManager(ABC):
    @abstractmethod
    def select(self, table, schema=None, columns=None):
        raise NotImplementedError

    @abstractmethod
    def insert(self, table, data, schema=None):
        raise NotImplementedError

    @abstractmethod
    def upsert(self, table, data, schema=None):
        raise NotImplementedError

    @abstractmethod
    def delete(self, table, col_pk, l_pk_values, schema=None):
        raise NotImplementedError

    @staticmethod
    @abstractmethod
    def to_pandas_df(data) -> pd.DataFrame:
        raise NotImplementedError
