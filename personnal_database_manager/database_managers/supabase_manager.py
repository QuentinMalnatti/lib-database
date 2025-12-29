import os
from typing import Any

import pandas as pd
from supabase import create_client

from personnal_database_manager.logger import LoggerDecoratorDbManager

from .abstract_db_manager import AbstractDbManager


class SupabaseManager(AbstractDbManager):
    TYPE_DATA = list[dict[str: Any]]

    def __init__(self):
        self.__supabase_db = create_client(
            supabase_url=os.getenv("DBURL"),
            supabase_key=os.getenv("DBKEY"))

    @LoggerDecoratorDbManager.log_success_as_success(
        stage="Select data",
        exception_to_catch=Exception,
        error_msg="Impossible to select data",
        to_raise=True
    )
    def select(self, table: str, schema: str = "public", columns: str = "*"):
        table_data = self.__supabase_db\
            .schema(schema)\
            .table(table)\
            .select(columns).execute()

        return table_data.data

    def insert(self, table: str, data: TYPE_DATA, schema: str = "public"):
        self.__supabase_db\
            .schema(schema)\
            .table(table)\
            .insert(data)\
            .execute()

    def upsert(self, table: str, data: TYPE_DATA, schema: str = "public"):
        self.__supabase_db\
            .schema(schema)\
            .table(table)\
            .upsert(data)\
            .execute()

    def delete(self, table: str, col_pk: str, l_pk_values: list, schema: str = "public"):
        self.__supabase_db\
            .schema(schema)\
            .table(table)\
            .delete()\
            .in_(col_pk, l_pk_values)\
            .execute()

    @staticmethod
    def to_pandas_df(data) -> pd.DataFrame:
        return pd.DataFrame(data)

    @staticmethod
    def from_pandas_df(df_pd) -> TYPE_DATA:
        return df_pd.to_dict("records")
