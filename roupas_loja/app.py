from app import create_app
from app.models import db, User

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()

        # Create default admin user
        if not User.query.filter_by(username="admin").first():
            user = User(username="admin", email="admin@email.com")
            user.set_password("1234")
            db.session.add(user)
            db.session.commit()
    
    app.run(debug=True)
