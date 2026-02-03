from database.db import SessionLocal
from database.models import User, Term, UserTerm


def get_or_create_user(telegram_id: int):
    session = SessionLocal()
    try:
        user = session.query(User).filter_by(telegram_id=telegram_id).first()
        if not user:
            user = User(telegram_id=telegram_id)
            session.add(user)
            session.commit()
        return user.id
    finally:
        session.close()


def add_term_to_user(telegram_id: int, term_name: str) -> bool:
    session = SessionLocal()
    try:
        user_id = get_or_create_user(telegram_id)
        term = session.query(Term).filter_by(term=term_name).first()
        if not term:
            return False

        exists = session.query(UserTerm).filter_by(
            user_id=user_id,
            term_id=term.id
        ).first()
        if exists:
            return False

        session.add(UserTerm(user_id=user_id, term_id=term.id))
        session.commit()
        return True
    finally:
        session.close()


def get_user_terms(telegram_id: int):
    session = SessionLocal()
    try:
        user = session.query(User).filter_by(telegram_id=telegram_id).first()
        if not user:
            return []

        return [ut.term for ut in user.terms]
    finally:
        session.close()

def remove_term_from_user(telegram_id: int, term_name: str) -> bool:
    session = SessionLocal()
    try:
        user = session.query(User).filter_by(telegram_id=telegram_id).first()
        if not user:
            return False

        term = session.query(Term).filter_by(term=term_name).first()
        if not term:
            return False

        user_term = session.query(UserTerm).filter_by(
            user_id=user.id,
            term_id=term.id
        ).first()

        if not user_term:
            return False

        session.delete(user_term)
        session.commit()
        return True
    finally:
        session.close()