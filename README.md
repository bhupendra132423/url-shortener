\# URL Shortener API



A backend REST API built with Django that shortens long URLs, tracks click counts, and uses Redis for caching.



\## Features

\- Shorten any long URL to a short code

\- Redirect to original URL using short code

\- Track click count for each shortened URL

\- Redis caching for fast redirects

\- PostgreSQL database for persistent storage



\## Tech Stack

\- Python 3.13

\- Django \& Django REST Framework

\- PostgreSQL

\- Redis



\## API Endpoints



| Method | Endpoint | Description |

|--------|----------|-------------|

| POST | /shorten/ | Shorten a long URL |

| GET | /{short\_code}/ | Redirect to original URL |

| GET | /stats/{short\_code}/ | Get URL stats and click count |



\## How to Run



1\. Clone the repository

2\. Install dependencies: pip install django djangorestframework redis psycopg2-binary

3\. Setup PostgreSQL and update settings.py

4\. Run: python manage.py migrate

5\. Start Redis server

6\. Run: python manage.py runserver



\## Example Usage



POST /shorten/

{"original\_url": "https://www.youtube.com"}



Response:

{"short\_url": "http://localhost:8000/tOr8zO", "short\_code": "tOr8zO"}

