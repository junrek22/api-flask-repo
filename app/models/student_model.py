from app.extensions import db


class Users(db.Model):

    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    firstname = db.Column(
        db.String(100),
        nullable=False
    )

    lastname = db.Column(
        db.String(100),
        nullable=False
    )

    age = db.Column(
        db.int,
        nullable=False
    )

    def to_dict(self):

        return {
            "id": self.id,
            "firstname": self.name,
            "lastname": self.course,
            "age": self.age
        }


