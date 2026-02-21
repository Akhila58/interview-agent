import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Database setup
DATABASE_URL = "postgresql://admin:admin123@localhost:5433/interview_db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Pattern model
class Pattern(Base):
    __tablename__ = "patterns"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    sequence_number = Column(Integer, nullable=False)

# Create table
Base.metadata.create_all(bind=engine)

# Insert data
db = SessionLocal()

patterns = [
    (1, "arrays"),
    (2, "strings"),
    (3, "searching"),
    (4, "sorting"),
    (5, "two pointers"),
    (6, "sliding window"),
    (7, "fast and slow pointers"),
    (8, "cyclic sort"),
    (9, "bitwise xor"),
    (10, "merge intervals"),
    (11, "In-Place reversal of a linked list"),
    (12, "breadth first search"),
    (13, "depth first search"),
    (14, "islands"),
    (15, "modified binary search"),
    (16, "top k elements"),
    (17, "two heaps"),
    (18, "k way merge"),
    (19, "subsets"),
    (20, "topological sort"),
    (21, "0/1 knapsack"),
    (22, "fibonacci number"),
    (23, "palindromic sequence"),
    (24, "longest common substring"),
]

try:
    added = 0
    skipped = 0
    
    for seq, name in patterns:
        existing = db.query(Pattern).filter(Pattern.name == name).first()
        if not existing:
            new_pattern = Pattern(name=name, sequence_number=seq)
            db.add(new_pattern)
            added += 1
        else:
            skipped += 1

    db.commit()
    print(f"\n✓ Success!")
    print(f"  Added: {added} patterns")
    print(f"  Skipped: {skipped} patterns (already exist)")
    print(f"  Total: {db.query(Pattern).count()} patterns in database")
    
except Exception as e:
    print(f"\n✗ Error: {e}")
    db.rollback()
finally:
    db.close()
