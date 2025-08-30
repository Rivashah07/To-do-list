from app import app, db, Task
from sqlalchemy import text

def migrate():
    with app.app_context():
        # Add priority column
        db.session.execute(text('ALTER TABLE task ADD COLUMN priority VARCHAR(20) DEFAULT "medium"'))
        
        # Add category column
        db.session.execute(text('ALTER TABLE task ADD COLUMN category VARCHAR(50)'))
        
        # Commit the changes
        db.session.commit()
        print('Migration completed successfully!')

if __name__ == '__main__':
    migrate()