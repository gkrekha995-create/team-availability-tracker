# Team Availability Tracker

## Project Description
The Team Availability Tracker is a web application built using Python Flask, SQLite, HTML, CSS, and JavaScript. It helps users view team members and manage their availability status.

## Features
- Displays team members with their names and roles.
- Shows available and unavailable members.
- Updates availability using checkboxes.
- Displays the total available-member count.
- Stores availability in an SQLite database.
- Shows an error if an update fails.
- Responsive layout for desktop and mobile screens.

## Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Project Structure
- `app.py` – Flask backend and API routes.
- `members.json` – Sample team member data.
- `team.db` – SQLite database.
- `static/index.html` – Dashboard page.
- `static/style.css` – Dashboard styling.
- `static/app.js` – Frontend functionality.
- `requirements.txt` – Python dependencies.

## Installation and Setup

1. Install Python 3.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python app.py
```

Open this address in your browser:

`http://127.0.0.1:5000`

## API Endpoints
- `GET /members` – Retrieves all team members.
- `PATCH /members/<id>` – Updates a member's availability.

## Testing
- Availability changes are saved in SQLite.
- Refreshing the page preserves saved availability.
- Failed update requests display an error and revert the checkbox.

## Screenshots

### Desktop Dashboard
![Team Availability Tracker Desktop](desktop.png)## Screenshots

### Desktop Dashboard
![Team Availability Tracker Desktop](desktop.png)

### Mobile Dashboard
![Team Availability Tracker Mobile](mobile.png)