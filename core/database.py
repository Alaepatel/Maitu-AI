import os
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
from core.logger import logger

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "alae_ai.db")

Base = declarative_base()

engine = create_engine(f'sqlite:///{DB_PATH}')
Base.metadata.create_all(engine)
SessionLocal = sessionmaker(bind=engine)

class Conversation(Base):
    __tablename__ = 'conversations'
    id = Column(Integer, primary_key=True)
    title = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)

class Message(Base):
    __tablename__ = 'messages'
    id = Column(Integer, primary_key=True)
    conversation_id = Column(Integer)
    role = Column(String(50)) # 'user' or 'ai'
    content = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)

class Memory(Base):
    __tablename__ = 'memories'
    id = Column(Integer, primary_key=True)
    category = Column(String(100))
    fact = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(engine)
SessionLocal = sessionmaker(bind=engine)

def save_message(role, content):
    db = SessionLocal()
    msg = Message(conversation_id=1, role=role, content=content)
    db.add(msg)
    db.commit()
    db.close()

# Add these to the very bottom of core/database.py

def add_memory(fact):
    db = SessionLocal()
    new_mem = Memory(fact=fact, category="general")
    db.add(new_mem)
    db.commit()
    db.close()

def get_all_memories():
    db = SessionLocal()
    memories = db.query(Memory).all()
    db.close()
    return memories

def delete_memory(memory_id):
    db = SessionLocal()
    mem = db.query(Memory).filter(Memory.id == memory_id).first()
    if mem:
        db.delete(mem)
        db.commit()
    db.close()

# Add this to the bottom of core/database.py

class Project(Base):
    __tablename__ = 'projects'
    id = Column(Integer, primary_key=True)
    name = Column(String(255))
    description = Column(Text)
    status = Column(String(50), default="Active")
    created_at = Column(DateTime, default=datetime.utcnow)

Base.metadata.create_all(engine) # Ensure the new table is created

def add_project(name, description):
    db = SessionLocal()
    proj = Project(name=name, description=description)
    db.add(proj)
    db.commit()
    db.close()

def get_all_projects():
    db = SessionLocal()
    projects = db.query(Project).all()
    db.close()
    return projects