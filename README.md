# Advanced Flask Todo List Application

A modern, feature-rich todo list application built with Flask, SQLAlchemy, and a responsive UI. This project demonstrates best practices in web development, database management, and user experience design.

## Features

- ✨ Modern, responsive user interface
- 📊 Task priority levels (High, Medium, Low)
- 🏷️ Task categorization
- ⏰ Due date tracking with overdue notifications
- 🔔 Visual feedback for overdue tasks
- 💫 Smooth animations and transitions
- 📱 Mobile-friendly design

## Technologies Used

- **Backend**: Flask, SQLAlchemy
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: SQLite
- **Design**: Modern CSS with animations

## Installation

1. Create a virtual environment:
   ```bash
   python3 -m venv .venv
   ```

2. Activate the virtual environment:
   ```bash
   source .venv/bin/activate  # On Unix/macOS
   .venv\Scripts\activate     # On Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   python3 -m flask run
   ```

5. Open http://127.0.0.1:5000 in your browser

## Project Structure

```
├── app.py                 # Main application file
├── requirements.txt       # Project dependencies
├── static/               # Static assets
│   └── css/
│       └── styles.css    # Application styles
├── templates/            # HTML templates
│   ├── index.html        # Main todo list template
│   └── layout.html       # Base template
└── todo.db              # SQLite database
```

## Features in Detail

### Task Management
- Create tasks with title, priority, category, and due date
- Mark tasks as complete
- Delete tasks
- Automatic overdue detection

### User Interface
- Clean, modern design
- Responsive layout for all devices
- Animated task transitions
- Visual priority indicators
- Category badges
- Overdue task highlighting

### Data Persistence
- SQLite database with SQLAlchemy ORM
- Automatic timezone handling
- Data migration support

## Future Enhancements

- User authentication and personal todo lists
- Task sharing capabilities
- Dark mode support
- Task search and filtering
- Data export/import
- Task recurring options
- Progress tracking and statistics

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.