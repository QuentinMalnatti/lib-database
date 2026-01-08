import os
from typing import Any

import pandas as pd
from supabase import create_client

from personnal_database_manager.logger import LoggerDecoratorDbManager, LoggerBaseDbManager

from .abstract_db_manager import AbstractDbManager


class SupabaseManager(AbstractDbManager):
    TYPE_DATA = list[dict[str: Any]]

    @LoggerDecoratorDbManager.log_success_as_success(
        stage="Connect to the Supabase database",
        exception_to_catch=Exception,
        error_msg="Impossible to connect",
        to_raise=True
    )
    def __init__(self):
        self.__supabase_db = create_client(
            supabase_url=os.getenv("DBURL"),
            supabase_key=os.getenv("DBKEY"))

    def select(self, table: str, schema: str = "public", columns: str = "*"):
        stage = "Select data from the database"
        LoggerBaseDbManager.print_stage(stage=stage)
        try:
            table_data = self.__supabase_db\
                .schema(schema)\
                .table(table)\
                .select(columns).execute()

            LoggerBaseDbManager.print_success(msg=stage)

            return table_data.data
        except Exception as e:
            print(e)
            LoggerBaseDbManager.handle_fail(
                stage=stage,
                to_raise=True,
                error_msg="Impossible to select data")

    @LoggerDecoratorDbManager.log_success_as_success(
        stage="Insert data into the database",
        exception_to_catch=Exception,
        error_msg="Impossible to insert data",
        to_raise=True
    )
    def insert(self, table: str, data: TYPE_DATA, schema: str = "public"):
        self.__supabase_db\
            .schema(schema)\
            .table(table)\
            .insert(data)\
            .execute()

    @LoggerDecoratorDbManager.log_success_as_success(
        stage="Upsert data into the database",
        exception_to_catch=Exception,
        error_msg="Impossible to upsert data",
        to_raise=True
    )
    def upsert(self, table: str, data: TYPE_DATA, schema: str = "public"):
        self.__supabase_db\
            .schema(schema)\
            .table(table)\
            .upsert(data)\
            .execute()

    @LoggerDecoratorDbManager.log_success_as_success(
        stage="Delete data from the database",
        exception_to_catch=Exception,
        error_msg="Impossible to delete data",
        to_raise=True
    )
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
