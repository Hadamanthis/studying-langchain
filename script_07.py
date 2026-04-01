from sqlalchemy import create_engine, delete, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
import dotenv
import os

class Base(DeclarativeBase):
    pass

class Memory(Base):
    __tablename__ = "memories"
    id: Mapped[int] = mapped_column(primary_key=True)
    content: Mapped[str] = mapped_column()

dotenv.load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)
Base.metadata.create_all(engine)

if __name__ == "__main__":
    with Session(engine) as session:
        memory1 = Memory(content = "O nome do usuário é Geovane")
        memory2 = Memory(content = "O usuário tem 32 anos")
        memory3 = Memory(content = "O usuário é programador e ama IA")

        session.execute(delete(Memory))
        session.commit()

        session.add_all([memory1, memory2, memory3])

        session.commit()

        memories = session.execute(select(Memory)).scalars().all()

        for mem in memories:
            print(mem.content)