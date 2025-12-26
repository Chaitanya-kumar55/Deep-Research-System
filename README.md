# Deep Research Backend (Django + Celery)

This project is a Django REST backend that accepts research queries, processes them asynchronously using Celery, and returns structured research results including summary, reasoning, cost tracking, and execution status.

---

## Architecture & Design Decisions

### High-Level Architecture

Client  
→ Django REST API  
→ Celery Worker  
→ Database (SQLite/PostgreSQL)

- **Django REST Framework** is used to expose APIs.
- **Celery** handles long-running research tasks asynchronously.
- **Redis** is used as the message broker.
- **django-celery-results** is used for task result tracking.
- **JWT Authentication** secures the APIs.

### Key Design Choices

- **Asynchronous execution** to avoid blocking API requests.
- **Status-based workflow** (`PENDING → RUNNING → COMPLETED`) for clear progress tracking.
- **Separation of concerns**:
  - Views: API handling
  - Tasks: Background execution
  - Services: Research logic
  - Models: Persistent data storage
- **Extensible structure** for future LLM or cost-based integrations.

---

## Continuation, Cost Tracking & Tracing

### Continuation (Polling)
- When a research request is submitted, the API immediately returns a `research_id`.
- Clients poll the status using:


GET /api/research/{id}/

- This allows continuation without blocking the initial request.

### Cost Tracking
Each research session records:
- `input_tokens`
- `output_tokens`
- `total_cost_usd`

This enables transparency and future billing or analytics support.

### Tracing & Monitoring
- Celery task executions are stored using `django-celery-results`.
- Each research session tracks:
- Creation time
- Update time
- Execution state
- Optional `trace_id` can be used for debugging and observability.

---

## Data Models

- **ResearchSession** – Core research entity and status
- **ResearchSummary** – Generated summary
- **ResearchReasoning** – Reasoning/explanation
- **ResearchCost** – Token usage and cost details

Each research session maintains clean one-to-one relationships with its result data.

---

## API Endpoints

### Authentication


POST /api/token/
POST /api/token/refresh/


---

### Start Research


POST /api/research/
Authorization: Bearer <access_token>


Request body:
```json
{
  "query": "Explain transformers simply"
}


Response:

{
  "research_id": 14,
  "status": "PENDING"
}

Get Research Status / Result
GET /api/research/{id}/
Authorization: Bearer <access_token>

Research History
GET /api/research/history/
Authorization: Bearer <access_token>


Returns all research sessions created by the authenticated user.

Setup & Run Instructions
1. Clone the Repository
git clone <repository_url>
cd deep_research_backend

2. Create & Activate Virtual Environment
python -m venv venv
venv\Scripts\activate

3. Install Dependencies
pip install -r requirements.txt

4. Environment Variables

Create a .env file:

DEBUG=True
SECRET_KEY=your-secret-key

5. Run Migrations
python manage.py migrate

6. Create Superuser
python manage.py createsuperuser

7. Start Redis
redis-server

8. Start Celery Worker
celery -A config worker -l info

9. Start Django Server
python manage.py runserver

Admin & Monitoring

Django Admin: http://127.0.0.1:8000/admin/

Monitor:

Research sessions

Celery task results

Task failures and retries

Key Highlights

Non-blocking asynchronous research execution

JWT-secured APIs

Background task retries and tracking

Cost, summary, and reasoning storage

Clean and scalable backend architecture

Conclusion

This project demonstrates a production-oriented Django backend with asynchronous processing, secure authentication, structured data modeling, and clear separation of responsibilities, making it easy to extend for real-world AI research workflows.