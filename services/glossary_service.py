import random

from database.db import SessionLocal
from database.models import Term

def add_term(term: str, definition: str) -> bool:
    session = SessionLocal()
    try:
        if session.query(Term).filter_by(term=term).first():
            return False
        session.add(Term(term=term, definition=definition))
        session.commit()
        return True
    finally:
        session.close()

def get_all_terms():
    session = SessionLocal()
    try:
        return session.query(Term).all()
    finally:
        session.close()

def get_term_of_the_day():
    session = SessionLocal()
    try:
        terms = session.query(Term).all()
        if not terms:
            return None
        return random.choice(terms)
    finally:
        session.close()

def get_term_by_id(term_id: int):
    session = SessionLocal()
    try:
        return session.query(Term).filter(Term.id == term_id).first()
    finally:
        session.close()


def get_random_term(exclude_id: int | None = None):
    session = SessionLocal()
    try:
        terms = session.query(Term).all()
        if not terms:
            return None

        if exclude_id is not None:
            terms = [t for t in terms if t.id != exclude_id]
            if not terms:
                return None

        return random.choice(terms)
    finally:
        session.close()