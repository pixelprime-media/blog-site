from app import app, db, User

with app.app_context():

    existing_user = User.query.filter_by(
        username='admin'
    ).first()

    if not existing_user:

        admin = User(
            username='admin',
            password='123'
        )

        db.session.add(admin)

        db.session.commit()

        print('Admin user created.')

    else:

        print('Admin already exists.')