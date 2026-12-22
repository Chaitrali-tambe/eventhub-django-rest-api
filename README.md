# EventHub – Event Reservation API

## Project Overview

EventHub is a RESTful backend API developed using Python, Django, and Django REST Framework. It allows users to create and manage events, reserve seats, track reservations, and cancel bookings.

The API includes validation to prevent overbooking and automatically updates available seats when reservations are created or cancelled.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- Postman

## Project Structure

```text
eventhub/
│
├── eventhub/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── events/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── middleware.py
│   └── urls.py
│
├── manage.py
├── db.sqlite3
└── README.md
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd eventhub
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install django djangorestframework
```

If a `requirements.txt` file is available, use:

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

The development server will start at:

http://127.0.0.1:8000/

## API Endpoints

Base URL:

`http://127.0.0.1:8000/api/`

### 1. Event APIs

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/api/events/` | Retrieve all events |
| POST | `/api/events/` | Create a new event |
| GET | `/api/events/{id}/` | Retrieve a specific event |
| PUT | `/api/events/{id}/` | Update an event |
| PATCH | `/api/events/{id}/` | Partially update an event |
| DELETE | `/api/events/{id}/` | Delete an event |

**Event Filtering**

- `/api/events/?status=upcoming` – Filter events by status.
- `/api/events/?venue=Mumbai` – Filter events by venue.

### 2. Reservation APIs

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/api/reservations/` | Retrieve all reservations |
| POST | `/api/reservations/` | Create a new reservation |
| GET | `/api/reservations/{id}/` | Retrieve a specific reservation |
| PUT | `/api/reservations/{id}/` | Update a reservation |
| PATCH | `/api/reservations/{id}/` | Partially update a reservation |
| DELETE | `/api/reservations/{id}/` | Delete a reservation |
| POST | `/api/reservations/{id}/cancel/` | Cancel a reservation and restore available seats |

**Reservation Filtering**

- `/api/reservations/?event_id=1` – Retrieve reservations for a specific event.

## Sample API Requests

### Create an Event

**POST** `/api/events/`

```json
{
    "title": "Python Workshop",
    "venue": "Mumbai",
    "date": "2027-01-15",
    "total_seats": 5,
    "available_seats": 5,
    "status": "upcoming"
}
```

### Create a Reservation

**POST** `/api/reservations/`

```json
{
    "event": 1,
    "attendee_name": "Rahul Patil",
    "attendee_email": "rahul@example.com",
    "seats_reserved": 2
}
```

### Cancel a Reservation

**POST** `/api/reservations/1/cancel/`

No request body is required.

## Design Decision

### Using ModelViewSet and DefaultRouter

I chose Django REST Framework's `ModelViewSet` along with `DefaultRouter` to implement the API endpoints.

This approach automatically provides standard CRUD operations such as creating, retrieving, updating, and deleting records. It reduces repetitive code and makes the application easier to maintain.

I also implemented custom serializer validation to prevent users from reserving more seats than are available. When a reservation is created, the available seat count is reduced. When a reservation is cancelled, the reserved seats are restored to the event.

## Key Features

- Create, retrieve, update, and delete events.
- Filter events by status and venue.
- Create and manage reservations.
- Validate seat availability to prevent overbooking.
- Automatically deduct available seats after a successful reservation.
- Cancel reservations and restore available seats.
- Filter reservations by event ID.
- Custom middleware for logging API requests, response status codes, and request processing time.

## Testing

The API can be tested using Postman.

Important test cases include:

1. Successfully create an event.
2. Retrieve all events.
3. Filter events by status and venue.
4. Successfully create a reservation.
5. Verify available seats decrease after booking.
6. Attempt to reserve more seats than available and verify a `400 Bad Request` response.
7. Cancel a reservation and verify seats are restored.
8. Filter reservations by event ID.
9. Verify request logs in the server terminal.
