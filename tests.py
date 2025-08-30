import unittest
from datetime import datetime, timedelta
from app import app, db, Task

class TodoTests(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.app = app.test_client()
        with app.app_context():
            db.create_all()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()

    def test_index_route(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Todo List', response.data)

    def test_add_task(self):
        response = self.app.post('/add', data={
            'content': 'Test Task',
            'priority': 'high',
            'category': 'testing',
            'due_date': (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d %H:%M')
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        with app.app_context():
            task = Task.query.filter_by(content='Test Task').first()
            self.assertIsNotNone(task)
            self.assertEqual(task.priority, 'high')
            self.assertEqual(task.category, 'testing')

    def test_complete_task(self):
        with app.app_context():
            task = Task(content='Test Task', priority='medium', category='testing')
            db.session.add(task)
            db.session.commit()
            task_id = task.id

        response = self.app.get(f'/complete/{task_id}', follow_redirects=True)
        self.assertEqual(response.status_code, 200)

        with app.app_context():
            task = Task.query.get(task_id)
            self.assertTrue(task.completed)

    def test_delete_task(self):
        with app.app_context():
            task = Task(content='Test Task', priority='low', category='testing')
            db.session.add(task)
            db.session.commit()
            task_id = task.id

        response = self.app.get(f'/delete/{task_id}', follow_redirects=True)
        self.assertEqual(response.status_code, 200)

        with app.app_context():
            task = Task.query.get(task_id)
            self.assertIsNone(task)

    def test_overdue_task(self):
        with app.app_context():
            task = Task(
                content='Overdue Task',
                priority='high',
                category='testing',
                due_at=datetime.now() - timedelta(days=1)
            )
            db.session.add(task)
            db.session.commit()

            self.assertTrue(task.is_overdue())

if __name__ == '__main__':
    unittest.main()