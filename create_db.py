from journal import create_app, db
from journal.models import User, Account
from werkzeug.security import generate_password_hash
import os


def setup_database():
    """Create database tables and seed initial data."""
    # Ensure instance directory exists
    os.makedirs('instance', exist_ok=True)

    app = create_app()
    with app.app_context():
        db.create_all()

        # Seed a default admin/test user if not present
        admin_email = 'admin@example.com'
        test_email = 'test@example.com'

        admin_user = User.query.filter_by(email=admin_email).first()
        if not admin_user:
            admin_user = User(
                username='Admin User',
                email=admin_email,
                password_hash=generate_password_hash('admin123', method='pbkdf2:sha256'),
                plan_type='premium'
            )
            db.session.add(admin_user)
            db.session.commit()

            # Create a default account for admin user
            default_account = Account(
                user_id=admin_user.id,
                account_name='Primary Account',
                account_type='live',
                balance=10000.0
            )
            db.session.add(default_account)
            db.session.commit()

        test_user = User.query.filter_by(email=test_email).first()
        if not test_user:
            test_user = User(
                username='Test User',
                email=test_email,
                password_hash=generate_password_hash('password123', method='pbkdf2:sha256'),
                plan_type='premium'
            )
            db.session.add(test_user)
            db.session.commit()

    print("Database tables created and initial data seeded.")


if __name__ == '__main__':
    setup_database()
