from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class Supplier(BaseModel):
    __tablename__ = "suppliers"

    name = Column(String(100), nullable=False, index=True)
    contact_name = Column(String(100))
    email = Column(String(100), unique=True, index=True)
    phone = Column(String(20))
    address = Column(String(200))

    products = relationship("Product", back_populates="supplier", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Supplier {self.name}>"
