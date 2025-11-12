from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "mysql+pymysql://root:todos@127.0.0.1:3306/todos" # docker run 3307:3306

engine = create_engine(DATABASE_URL, echo=True) #echo=True은 어떤 SQL이 실행되는 지 출력해줌
SessionFactory = sessionmaker(autocommit=False, autoflush=False, bind=engine)

from sqlalchemy import select

with engine.connect() as conn:
    result = conn.execute(select(1))
    print(result.scalar_one())

def get_db():
    session = SessionFactory()
    try:
        yield session
    finally:
        session.close()