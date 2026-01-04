from app import app
from models import db, Hero, Power, HeroPower

with app.app_context():
    db.drop_all()
    db.create_all()

    hero = Hero(name="Gwen Stacy", super_name="Spider-Gwen")
    power = Power(name="super strength", description="gives the wielder super-human strengths")

    db.session.add_all([hero, power])
    db.session.commit()

    hp = HeroPower(strength="Average", hero_id=hero.id, power_id=power.id)
    db.session.add(hp)
    db.session.commit()
