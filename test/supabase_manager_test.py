from datetime import datetime
import pandas as pd

from personnal_database_manager.database_managers.supabase_manager import SupabaseManager


def test_supabase_manager():
    dt_exec = f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S.%f')}+00:00"

    supabase_manager = SupabaseManager()

    t_a_init = supabase_manager.select("table_a")
    df_a = supabase_manager.to_pandas_df(t_a_init)
    df_a.loc[:, "created_at"] = dt_exec

    l_data_to_add = [
        {"id": 3, "created_at": dt_exec, "col_a": "test_run"},
        {"id": 4, "created_at": dt_exec, "col_a": "test_run"},
        {"id": 5, "created_at": dt_exec, "col_a": "test_run"}]

    df_data_to_add = supabase_manager.to_pandas_df(l_data_to_add)

    df_data_to_upsert = pd.concat([df_a, df_data_to_add])
    l_data_to_upsert = supabase_manager.from_pandas_df(df_data_to_upsert)
    supabase_manager.upsert("table_a", l_data_to_upsert)

    t_a_upserted = supabase_manager.select("table_a")

    if t_a_upserted != l_data_to_upsert:
        print(t_a_upserted)
        print(l_data_to_upsert)
        raise Exception("FAIL TEST Upsert")

    supabase_manager.delete("table_a", "id", [3, 4, 5])
    t_a_deleted = supabase_manager.select("table_a")
    l_data_final = supabase_manager.from_pandas_df(df_a)
    if t_a_deleted != l_data_final:
        print(t_a_deleted)
        print(l_data_final)
        raise Exception("FAIL TEST Delete")


if __name__ == "__main__":
    test_supabase_manager()
