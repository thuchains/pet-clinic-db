from sqlalchemy import create_engine, Integer, String, DateTime, ForeignKey, Table, Column
from sqlalchemy.orm import declarative_base, Mapped, mapped_column, relationship, sessionmaker
from datetime import datetime

Base = declarative_base()
engine = create_engine('sqlite:///clinic.db')

Session = sessionmaker(bind=engine)
session = Session() #Create Sessions


appointments = Table(
    'appointments',
    Base.metadata,
    Column('veterinarian_id', Integer, ForeignKey('veterinarians.id')),
    Column('owner_id', Integer, ForeignKey('owners.id'))

)


class Owners(Base):
    __tablename__ = 'owners'

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(200), nullable=False)
    last_name: Mapped[str] = mapped_column(String(200), nullable=False)
    phone: Mapped[str] = mapped_column(String(15), nullable=False)
    email: Mapped[str] = mapped_column(String(220), nullable=False, unique=True)

    pets: Mapped[list['Pets']] = relationship('Pets', back_populates='owner')

class Pets(Base):
    __tablename__ = 'pets'

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(200), nullable=False)
    last_name: Mapped[str] = mapped_column(String(200), nullable=False)
    species: Mapped[str] = mapped_column(String(100), nullable=False)
    breed: Mapped[str] = mapped_column(String(150))
    age: Mapped[int] = mapped_column(Integer)
    owner_id: Mapped[int] = mapped_column(ForeignKey('owners.id'), nullable=False)

    owner: Mapped['Owners'] = relationship('Owners', back_populates='pets')
    # veterinarians: Mapped[list['Veterinarians']] = relationship('Veterinarians')
    


class Veterinarians(Base):
    __tablename__ = 'veterinarians'

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(200), nullable=False)
    last_name: Mapped[str] = mapped_column(String(200), nullable=False)
    specialization: Mapped[str] = mapped_column(String(200))
    email: Mapped[str] = mapped_column(String(220), nullable=False, unique=True)

    # owner: Mapped['Owners'] = relationship('Owners')
    # pets: Mapped[list['Pets']] = relationship('Pets')


owners = [
    Owners(first_name='Sara', last_name='Landry', phone='5551234567', email='sara.landry@email.com'),
    Owners(first_name='Bruce', last_name='Lee', phone='5559876543', email='bruce.lee@email.com'),
    Owners(first_name='Tina', last_name='Nguyen', phone='5552461357', email='tina.nguyen@email.com')
]

pets = [
    Pets(first_name='Spunky', last_name='Lee', species='dog', breed='mini poodle', age=17, owner_id=2),
    Pets(first_name='George', last_name='Landry', species='bird', breed='parrot', age=5, owner_id=1),
    Pets(first_name='Tom', last_name='Lee', species='chicken', breed='silkie', age=2, owner_id=2),
    Pets(first_name='Luna', last_name='Nguyen', species='cat', breed='ragdoll', age=1, owner_id=3),
    Pets(first_name='Khalyla', last_name='Nguyen', species='cat', breed='toroiseshell', age=3, owner_id=3),
    Pets(first_name='Bolt', last_name='Landry', species='dog', breed='toroiseshell', age=8, owner_id=1)
]

veterinarians = [
    Veterinarians(first_name='Thomas', last_name='Shelby', specialization='surgery', email='thomas.shelby@email.com'),
    Veterinarians(first_name='Emily', last_name='Lu', specialization='dermatology', email='emily.lu@email.com')
]

# session.add_all(owners)
# session.add_all(pets)
session.add_all(veterinarians)
session.commit()
  





Base.metadata.create_all(bind=engine)






