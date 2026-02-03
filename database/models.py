from sqlalchemy import Column, Integer, String, Text, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy import ForeignKey, UniqueConstraint


from database.db import Base



class Term(Base):
    __tablename__ = "terms"

    id = Column(Integer, primary_key=True)
    term = Column(String(255), unique=True, nullable=False)
    definition = Column(Text, nullable=False)

    is_term_of_day = Column(Boolean, default=False)

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    telegram_id = Column(Integer, unique=True, nullable=False)

    terms = relationship("UserTerm", back_populates="user")


class UserTerm(Base):
    __tablename__ = "user_terms"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    term_id = Column(Integer, ForeignKey("terms.id"))

    user = relationship("User", back_populates="terms")
    term = relationship("Term")

    __table_args__ = (
        UniqueConstraint("user_id", "term_id"),
    )