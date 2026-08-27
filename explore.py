from sqlalchemy import create_engine, text

DATABASE_URL = "postgresql://library_user:library_pass@localhost:5432/library_db"

engine = create_engine(DATABASE_URL)

with engine.connect() as connection:
    result = connection.execute(text("SELECT title, author FROM books LIMIT 3"))
    for row in result:
        print(row)