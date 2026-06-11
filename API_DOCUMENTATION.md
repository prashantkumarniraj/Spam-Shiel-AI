# Spam Shield AI - API Documentation

## Base URL
```
http://localhost:5000
```

---

## Authentication Endpoints

### 1. Register User
**Endpoint:** `POST /register`  
**Type:** Form submission  
**Access:** Public

**Request Parameters:**
```
username (string, required) - 3-64 characters
email (string, required) - Valid email format
password (string, required) - Minimum 6 characters
confirm_password (string, required) - Must match password
```

**Response:**
- Success: Redirect to login page with success message
- Error: Rendered registration page with error message

**Example:**
```html
<form method="POST" action="/register">
    <input type="text" name="username" value="john_doe">
    <input type="email" name="email" value="john@example.com">
    <input type="password" name="password" value="secure123">
    <input type="password" name="confirm_password" value="secure123">
    <button type="submit">Register</button>
</form>
```

---

### 2. Login User
**Endpoint:** `POST /login`  
**Type:** Form submission  
**Access:** Public

**Request Parameters:**
```
username (string, required) - Registered username
password (string, required) - Account password
```

**Response:**
- Success: Redirect to dashboard
- Error: Rendered login page with error message

**Example:**
```html
<form method="POST" action="/login">
    <input type="text" name="username" value="john_doe">
    <input type="password" name="password" value="secure123">
    <button type="submit">Login</button>
</form>
```

---

### 3. Logout User
**Endpoint:** `GET /logout`  
**Type:** Direct link  
**Access:** Authenticated users only

**Response:**
- Success: Redirect to homepage with logout message
- Error: Redirect to login (if not authenticated)

---

## Page Routes

### 4. Landing Page
**Endpoint:** `GET /`  
**Access:** Public

**Response:** HTML landing page with features and CTAs

---

### 5. Dashboard
**Endpoint:** `GET /dashboard`  
**Access:** Authenticated users only

**Response:** Dashboard with statistics and charts

---

### 6. Email Analyzer
**Endpoint:** `GET /analyzer`  
**Access:** Authenticated users only

**Response:** Email analyzer interface

---

### 7. Prediction History
**Endpoint:** `GET /history`  
**Type:** GET  
**Access:** Authenticated users only  
**Query Parameters:**
```
page (integer, optional) - Page number for pagination, default: 1
```

**Response:** History page with predictions table

---

## API Endpoints

### 8. Analyze Email
**Endpoint:** `POST /api/analyze`  
**Type:** JSON API  
**Access:** Authenticated users only  
**Content-Type:** application/json

**Request Body:**
```json
{
    "email_text": "Your email content here..."
}
```

**Response (Success):**
```json
{
    "success": true,
    "prediction": "spam",
    "confidence": 85.5,
    "probability_spam": 85.5,
    "probability_ham": 14.5,
    "prediction_id": 42
}
```

**Response (Error):**
```json
{
    "success": false,
    "message": "Error message explaining what went wrong"
}
```

**HTTP Status Codes:**
- 200: Successful prediction
- 400: Bad request (empty or too long email)
- 500: Server error

**Example JavaScript:**
```javascript
const response = await fetch('/api/analyze', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify({
        email_text: 'CONGRATULATIONS! You won $1000000!'
    })
});

const data = await response.json();
console.log(data.prediction);      // "spam" or "ham"
console.log(data.confidence);      // 85.5
console.log(data.probability_spam); // 85.5
```

---

### 9. Get Dashboard Statistics
**Endpoint:** `GET /api/dashboard-stats`  
**Type:** JSON API  
**Access:** Authenticated users only

**Response:**
```json
{
    "total_analyses": 42,
    "total_spam": 15,
    "total_safe": 27,
    "spam_percentage": 35.7
}
```

**Example JavaScript:**
```javascript
const response = await fetch('/api/dashboard-stats');
const data = await response.json();
console.log(data.total_analyses);
console.log(data.spam_percentage);
```

---

### 10. Get Single Prediction
**Endpoint:** `GET /api/prediction/<prediction_id>`  
**Type:** JSON API  
**Access:** Authenticated users only (own predictions only)

**URL Parameters:**
```
prediction_id (integer, required) - ID of the prediction
```

**Response (Success):**
```json
{
    "success": true,
    "prediction": {
        "id": 42,
        "is_spam": true,
        "confidence": 85.5,
        "probability_spam": 85.5,
        "probability_ham": 14.5,
        "created_at": "2024-06-11 10:30:45",
        "email_preview": "CONGRATULATIONS! You have won..."
    }
}
```

**Response (Not Found):**
```json
{
    "success": false,
    "message": "Prediction not found"
}
```

---

### 11. Get Recent Predictions
**Endpoint:** `GET /api/predictions/recent`  
**Type:** JSON API  
**Access:** Authenticated users only

**Query Parameters:**
```
limit (integer, optional) - Number of predictions to return, default: 10, max: 100
```

**Response:**
```json
{
    "success": true,
    "predictions": [
        {
            "id": 42,
            "is_spam": true,
            "confidence": 85.5,
            "probability_spam": 85.5,
            "probability_ham": 14.5,
            "created_at": "2024-06-11 10:30:45",
            "email_preview": "CONGRATULATIONS! You have won..."
        },
        {
            "id": 41,
            "is_spam": false,
            "confidence": 92.3,
            "probability_spam": 7.7,
            "probability_ham": 92.3,
            "created_at": "2024-06-11 10:25:10",
            "email_preview": "Hi, thanks for the meeting..."
        }
    ]
}
```

---

## Error Handling

### Authentication Errors
- **Not Logged In:** Redirects to login page
- **Session Expired:** Message "Session expired. Please login again."
- **No Permission:** Message "You do not have permission to access this resource."

### Input Validation Errors
```json
{
    "success": false,
    "message": "Email text cannot be empty"
}
```

```json
{
    "success": false,
    "message": "Email text is too long (max 50,000 characters)"
}
```

### Server Errors
```json
{
    "success": false,
    "message": "An error occurred: [error details]"
}
```

---

## Authentication

All endpoints except registration, login, and landing page require user authentication.

Authentication is managed via Flask-Login:
- Session-based authentication
- Secure cookies
- CSRF protection

**Session Management:**
- Login: Creates secure session cookie
- Logout: Destroys session cookie
- Timeout: 24 hours (configurable in config.py)

---

## Rate Limiting

Currently not implemented, but recommended for production:
- 10 requests per minute for login/register
- 100 requests per minute for API endpoints

---

## CORS Headers

CORS is not enabled by default. For cross-origin requests, enable in app.py:

```python
from flask_cors import CORS
CORS(app)
```

---

## Data Models

### User Model
```python
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
```

### Prediction Model
```python
class Prediction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    email_text = db.Column(db.Text, nullable=False)
    is_spam = db.Column(db.Boolean, nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    probability_spam = db.Column(db.Float, nullable=False)
    probability_ham = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
```

---

## Response Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 302 | Redirect (login success) |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Server Error |

---

## Testing with cURL

### Register User
```bash
curl -X POST http://localhost:5000/register \
  -d "username=testuser&email=test@example.com&password=test123&confirm_password=test123"
```

### Login User
```bash
curl -X POST http://localhost:5000/login \
  -d "username=testuser&password=test123" \
  -c cookies.txt
```

### Analyze Email
```bash
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -b cookies.txt \
  -d '{"email_text": "Click here to claim your prize!"}'
```

### Get Dashboard Stats
```bash
curl http://localhost:5000/api/dashboard-stats \
  -b cookies.txt
```

---

## Testing with Python Requests

```python
import requests

session = requests.Session()

# Register
response = session.post('http://localhost:5000/register', data={
    'username': 'testuser',
    'email': 'test@example.com',
    'password': 'test123',
    'confirm_password': 'test123'
})

# Login
response = session.post('http://localhost:5000/login', data={
    'username': 'testuser',
    'password': 'test123'
})

# Analyze email
response = session.post('http://localhost:5000/api/analyze', json={
    'email_text': 'CONGRATULATIONS! You won $1000000!'
})
print(response.json())

# Get stats
response = session.get('http://localhost:5000/api/dashboard-stats')
print(response.json())
```

---

## Testing with JavaScript Fetch

```javascript
// Register
const registerData = new FormData();
registerData.append('username', 'testuser');
registerData.append('email', 'test@example.com');
registerData.append('password', 'test123');
registerData.append('confirm_password', 'test123');

fetch('/register', {
    method: 'POST',
    body: registerData
});

// Login
const loginData = new FormData();
loginData.append('username', 'testuser');
loginData.append('password', 'test123');

fetch('/login', {
    method: 'POST',
    body: loginData
});

// Analyze
fetch('/api/analyze', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
        email_text: 'CONGRATULATIONS! You won $1000000!'
    })
}).then(r => r.json()).then(data => console.log(data));

// Stats
fetch('/api/dashboard-stats')
    .then(r => r.json())
    .then(data => console.log(data));
```

---

## Deployment Considerations

### Security Headers to Add
```python
@app.after_request
def set_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'SAMEORIGIN'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    return response
```

### HTTPS in Production
Set in config.py:
```python
SESSION_COOKIE_SECURE = True
SESSION_COOKIE_HTTPONLY = True
```

---

## Version History

- **v1.0.0** - Initial release with full features

---

**For more information, see [README.md](README.md)**
