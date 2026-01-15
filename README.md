# HIPAA-Compliant Telemedicine Platform Backend

A comprehensive Django REST Framework backend for a telemedicine platform with enterprise-grade security and HIPAA compliance.

## Features

### Core Functionality
- User authentication and authorization (JWT-based)
- Multi-role support (Patient, Doctor, Admin, Staff)
- Appointment scheduling and management
- Video call integration ready
- Secure messaging system with WebSocket support
- Medical records management
- Prescription and lab test management
- Payment processing with Stripe integration
- Insurance management

### Security & Compliance
- HIPAA-compliant encryption at rest and in transit
- Role-based access control (RBAC)
- Row-level security for medical records
- Immutable audit logging for all PHI access
- Multi-database architecture (primary + encrypted PHI database)
- Account lockout after failed login attempts
- Rate limiting and throttling
- Consent management for data usage
- Data retention policies

### Background Tasks
- Appointment reminders (24-hour and 1-hour)
- Automatic no-show marking
- Message notifications
- Compliance reporting
- Doctor license verification
- Record archival

### API Documentation
- OpenAPI/Swagger documentation at `/api/docs/`
- Auto-generated API schema at `/api/schema/`

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and configure:
   ```bash
   cp .env.example .env
   ```

5. Run migrations:
   ```bash
   python manage.py migrate
   ```

6. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```

7. Run development server:
   ```bash
   python manage.py runserver
   ```

8. Start Celery worker (in another terminal):
   ```bash
   celery -A config worker -l info
   ```

9. Start Celery beat (for scheduled tasks):
   ```bash
   celery -A config beat -l info
   ```

## Database Setup

The platform uses two PostgreSQL databases:
- **Primary DB**: User profiles, appointments, sessions
- **PHI DB**: Encrypted medical records, sensitive health data

Both are configured in `config/settings.py` with separate credentials.

## API Endpoints

### Authentication
- `POST /api/v1/auth/register/` - User registration
- `POST /api/v1/auth/login/` - User login
- `POST /api/v1/auth/logout/` - User logout
- `POST /api/v1/auth/refresh_token/` - Refresh access token
- `GET /api/v1/auth/me/` - Get current user profile
- `POST /api/v1/auth/change_password/` - Change password

### Appointments
- `GET /api/v1/appointments/` - List appointments
- `POST /api/v1/appointments/book/` - Book new appointment
- `POST /api/v1/appointments/{id}/cancel/` - Cancel appointment
- `POST /api/v1/appointments/{id}/start_call/` - Start video call
- `POST /api/v1/appointments/{id}/end_call/` - End video call
- `POST /api/v1/appointments/available_slots/` - Get available slots

### Medical Records
- `GET /api/v1/medical-records/records/` - List records
- `GET /api/v1/medical-records/records/{id}/` - View record
- `GET /api/v1/medical-records/records/summary/` - Health summary
- `POST /api/v1/medical-records/prescriptions/` - Create prescription
- `GET /api/v1/medical-records/prescriptions/` - List prescriptions
- `POST /api/v1/medical-records/lab-tests/order/` - Order lab test
- `POST /api/v1/medical-records/lab-tests/{id}/add_result/` - Add lab results

### Messaging
- `GET /api/v1/messages/conversations/` - List conversations
- `POST /api/v1/messages/conversations/start_conversation/` - Start conversation
- `POST /api/v1/messages/conversations/{id}/send_message/` - Send message
- `WS /ws/chat/{conversation_id}/` - WebSocket chat

### Payments
- `POST /api/v1/payments/create_payment/` - Create payment
- `POST /api/v1/payments/{id}/confirm_payment/` - Confirm payment

## WebSocket Configuration

For real-time messaging, configure channels:

```python
# config/asgi.py handles WebSocket routing
# Connect to /ws/chat/{conversation_id}/ with authentication token
```

## Testing

Run tests:
```bash
pytest tests/ --cov=apps
```

## Environment Variables

See `.env.example` for all required variables. Key ones:

- `SECRET_KEY` - Django secret key
- `DEBUG` - Debug mode
- `DB_NAME`, `DB_USER`, `DB_PASSWORD` - Primary database
- `PHI_DB_NAME`, `PHI_DB_USER`, `PHI_DB_PASSWORD` - PHI database
- `REDIS_URL` - Redis connection
- `STRIPE_SECRET_KEY` - Stripe API key
- `EMAIL_HOST_PASSWORD` - SendGrid API key

## Deployment

### Using Gunicorn:
```bash
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

### Using Daphne (with WebSocket):
```bash
daphne -b 0.0.0.0 -p 8000 config.asgi:application
```

### Environment Settings:
1. Set `DEBUG=False`
2. Configure allowed hosts
3. Use strong `SECRET_KEY`
4. Enable HTTPS
5. Configure database backups
6. Set up monitoring and alerting

## HIPAA Compliance

This backend implements:
- Encryption at rest and in transit (TLS 1.2+)
- Audit logging for all PHI access
- Access control and authentication
- Data integrity checks
- User authentication and authorization
- Secure file uploads
- Regular security audits
- Breach notification procedures
- Data retention policies

## License

Proprietary - Not for commercial use without permission
