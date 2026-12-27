from app import create_app
from app.extensions import db
# from app.models.student_model import Student

app = create_app()

if __name__ == "__main__":

    with app.app_context():
        try:
            with db.engine.connect() as connection:
                print("PostGreSQL connected succesfully.")
        except Exception as e:
            print("Database connection failed: ",e)
    #     db.create_all()

    app.run(debug=True)
