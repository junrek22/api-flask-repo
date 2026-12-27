from sqlalchemy import text
from app.extensions import db

def get_Users():
    stmt = text("SELECT * FROM users")

    result = db.session.execute(stmt)

    users = result.mappings().all()

    return [dict(user) for user in users]


def create_Users(data):
    stmt = text("INSERT INTO users (first_name, last_name, age) VALUES (:first_name, :last_name, :age) RETURNING *")

    result = db.session.execute(stmt , {
        "first_name" : data.get("first_name"),
        "last_name" : data.get('last_name'),
        "age" : data.get("age")
    })

    user = result.mappings().one()

    db.session.commit()

    return dict(user)
 
def get_User(id):
    stmt = text("SELECT * FROM users WHERE id = :id")

    result = db.session.execute(stmt, {
        "id": id
    })

    user = result.mappings().one_or_none()

    return dict(user) if user else None


def update_user(data, id):
    stmt = text("UPDATE users SET first_name = :first_name, last_name = :last_name, age = :age WHERE id = :id RETURNING *")

    result = db.session.execute(stmt, {
        "id" : id,
        "first_name" : data.get("first_name"),
        "last_name" : data.get("last_name"),
        "age" : data.get("age")
    })

    user = result.mappings().one_or_none()

    if user is None:
        db.session.rollback()
        return False
    
    db.session.commit()

    return True

def delete_user(id):

    stmt = text("DELETE FROM users WHERE id = :id RETURNING id")

    result = db.session.execute(stmt, {
        "id" : id
    })

    user = result.scalar_one_or_none()

    if user is None:
        db.session.rollback()
        return False

    db.session.commit()

    return True
    