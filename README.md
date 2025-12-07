# Used PC Builder

A Platform designed to help builders find the best deals on both new and used computer parts. Like PC Part Picker, it lets users select and compare components for compatibility, but with the added benefit of including secondhand options for budget friendly builds. Whether you're upgrading, building from scratch, or saving money with pre-owned parts, Used PC Picker makes it easy to plan and optimize your setup.

## Getting Started

### Prerequisites

- Python 3.12+
- UV (Python package manager)

### Installation

1. **Clone the repository** (If you don't have it yet)
```bash
   git clone <repo url>
   cd used-pc-builder
```

2. **Navigate to backend folder**
```bash
   cd backend
```

3. **Install UV** (if you don't have it)
```bash
   pip install uv
```

4. **Install dependencies**
```bash
   uv sync
```

5. **Set up the database**
```bash
   cd src
   uv run python setup_db.py
```

6. **Set up CORS Middleware** (replace existing IP with your own IPv4)
```bash
       allow_origins=["http://YOURIP:3000"],
```

7. **Run the server**
```bash
   uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

7. **Access the API**
   - API Documentation: http://127.0.0.1:8000/docs
   - Alternative Docs: http://127.0.0.1:8000/redoc

## Postman Testing
[Link to Postman Collection](https://jlegaspi19-4637332.postman.co/workspace/John-Legaspi's-Workspace~962320cb-aaf8-4b1f-83a3-b8fcb47173ab/collection/49662005-7aa85ea5-1531-4837-9171-d0d975954bc7?action=share&source=copy-link&creator=49662005)

Make sure to run this test first or make sure there are no other builds saved in the local database. 


## Project Structure
```
used-pc-builder/
├── backend/                   # Backend API
│   ├── src/
│   │   ├── app/
│   │   │   ├── core/          # Database and config
│   │   │   ├── models/        # SQLAlchemy models
│   │   │   ├── schemas/       # Pydantic schemas
│   │   │   ├── repository/    # Database operations
│   │   │   ├── routes/        # API endpoints
│   │   │   ├── services/      # Business logic
│   │   │   └── main.py        # FastAPI application
│   │   └── setup_db.py        # Database initialization
│   ├── pyproject.toml         # Project dependencies
│   └── uv.lock                # Locked dependencies
├── frontend/                  # Frontend 
└── README.md                  # This file
```