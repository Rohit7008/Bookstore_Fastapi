from db import engine
from sqlalchemy import inspect

def main():
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print("tables:", tables)
    for table in tables:
        print(f"Table: {table}")
        for col in inspector.get_columns(table):
            print(f" - {col['name']} : {col['type']}")

if __name__ == '__main__':
    main()
