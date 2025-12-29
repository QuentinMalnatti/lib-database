from personnal_database_manager.database_managers.supabase_manager import SupabaseManager


def test_supabase_manager():
    supabase_manager = SupabaseManager()
    t_a = db_manager_test.select("table_a", columns="id")


if __name__ == "__main__":
    db_manager_test = SupabaseManager()
    t_a = db_manager_test.select("table_a")
    print(t_a)
    df_a = db_manager_test.to_pandas_df(t_a)
    print(df_a)
    print(db_manager_test.from_pandas_df(df_a))
