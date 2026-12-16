from setuptools import setup

setup(
    name="PersonalDatabaseManager",
    url="https://github.com/QuentinMalnatti/lib-database",
    author="Quentin Malnatti",
    packages=["personal_database_manager", "personal_database_manager.database_managers"],
    install_requires=["personal_logger", "supabase", "pandas"],
    version="1.0.1",
    description="Personal database manager",
    long_description=open("README.md").read(),
)