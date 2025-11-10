# Task Management System

This project is a simple Task Management System built in Python. It allows users to create, manage, and track their tasks.

## Features

*   **Task Creation:** Add new tasks with titles, descriptions, due dates, and priorities.
*   **Task Listing:** View all tasks, optionally filtered by priority or due date.
*   **Task Completion:** Mark tasks as complete.
*   **Task Editing:** Modify existing task details.
*   **Data Persistence:** Tasks are stored in a JSON file, ensuring data is saved between sessions.

## Getting Started

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd task-management-system
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Linux/macOS
    # venv\Scripts\activate  # On Windows
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the application:**
    ```bash
    python main.py
    ```

## Usage

The application is command-line based.  Here's a brief overview of available commands:

*   `add`: Add a new task. The program will prompt you for details.
*   `list`: List all tasks.  Use `--priority <priority>` to filter by priority (e.g., `--priority high`). Use `--due <YYYY-MM-DD>` to filter by tasks due on that date.
*   `complete <task_id>`: Mark the task with the given ID as complete.
*   `edit <task_id>`: Edit the details of the task with the given ID.
*   `help`: Display available commands and options.

## Configuration

The task data is stored in a JSON file named `tasks.json`. This file is created automatically if it doesn't exist. You can customize the location of this file by modifying the `TASK_FILE` constant in `utils.py`.

## Contributing

Contributions are welcome!  Feel free to submit pull requests with bug fixes, new features, or improvements to the documentation.

## License

This project is licensed under the MIT License.

Additional details added.


Additional details added.
