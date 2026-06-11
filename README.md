# Spam Shield AI - AI-Powered Spam Email Classifier

<div align="center">

![Spam Shield AI](https://img.shields.io/badge/Spam%20Shield%20AI-Production%20Ready-brightgreen)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Flask](https://img.shields.io/badge/Flask-2.3+-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Status](https://img.shields.io/badge/Status-Active%20Development-blue)

A professional-grade AI-powered spam email classifier web application built with Flask and Scikit-Learn. Perfect for a Computer Science student portfolio.

[Features](#features) • [Installation](#installation) • [Usage](#usage) • [Project Structure](#project-structure) • [Technologies](#technologies)

</div>

---

## 📋 Features

### 🤖 Machine Learning
- **Advanced Model**: Logistic Regression with TF-IDF vectorization
- **High Accuracy**: Trained on diverse spam/ham email dataset
- **Real-time Predictions**: Instant spam detection with confidence scores
- **Probability Breakdown**: Detailed spam vs. safe email probabilities

### 👤 User Authentication
- **Secure Registration**: Password hashing with Werkzeug
- **Session Management**: Flask-Login with secure sessions
- **Email Validation**: Client and server-side validation
- **Password Strength**: Requirements for secure passwords

### 📊 Dashboard & Analytics
- **Statistics Cards**: Total emails, spam, safe emails, spam percentage
- **Interactive Charts**: Pie chart and bar charts using Chart.js
- **Recent Predictions**: Quick view of latest analysis
- **Prediction History**: Complete email analysis records with pagination

### 📝 Email Analyzer
- **Large Text Area**: For pasting email content
- **Real-time Loading**: Smooth loading animations
- **Detailed Results**: Prediction, confidence, and probabilities
- **Progress Bars**: Visual confidence representation
- **Error Handling**: User-friendly error messages

### 📚 Prediction History
- **Complete Records**: All user predictions stored in database
- **Expandable Details**: Click rows to view full email text
- **Pagination**: Navigate through predictions easily
- **Timestamps**: Date and time of each analysis
- **Sorting & Filtering**: Organized prediction display

### 🎨 Modern UI/UX
- **Dark Mode Theme**: Eye-friendly dark background
- **Glassmorphism Design**: Modern frosted glass card effects
- **Gradient Colors**: Purple-blue gradient theme
- **Responsive Design**: Mobile, tablet, and desktop optimized
- **Smooth Animations**: Professional transitions and effects
- **Bootstrap 5**: Professional component library

### 🔒 Security Features
- **Password Hashing**: Secure password storage
- **Form Validation**: Both client and server-side
- **CSRF Protection**: Built-in Flask security
- **Session Handling**: Secure session management
- **Input Sanitization**: Protection against injection attacks

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone/Download Project

```bash
# Navigate to desktop
cd ~/Desktop

# The project folder should be named 'spam-shield-ai'
cd spam-shield-ai
```

### Step 2: Create Virtual Environment

```bash
# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Train the Machine Learning Model

Before running the application, train the spam classification model:

```bash
python -m model.train
```

**Output:**
```
Loading dataset...
Dataset loaded: 100 samples
Preprocessing text...
Encoding labels...
Splitting data into training and testing sets...
Vectorizing text using TF-IDF...
Training Logistic Regression model...

Evaluating model...
Accuracy:  0.9500
Precision: 0.9333
Recall:    0.9333
F1-Score:  0.9333

Saving model to model/spam_model.pkl...
Saving vectorizer to model/vectorizer.pkl...

Model training complete!
```

This will create:
- `model/spam_model.pkl` - Trained classification model
- `model/vectorizer.pkl` - TF-IDF vectorizer

### Step 5: Run the Application

```bash
python app.py
```

**Output:**
```
✓ Model files found

🚀 Starting Spam Shield AI application...
📍 Access the app at: http://localhost:5000
Press CTRL+C to stop the server

 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://0.0.0.0:5000
```

### Step 6: Access the Application

Open your web browser and navigate to:
```
http://localhost:5000
```

---

## 💻 Usage Guide

### 1. Create Account

1. Click **Register** button on homepage
2. Fill in:
   - Username (3-64 characters)
   - Email address
   - Password (6+ characters)
   - Confirm password
3. Click **Create Account**
4. You'll be redirected to login page

### 2. Login

1. Enter your username and password
2. Click **Login**
3. You'll be taken to your dashboard

### 3. Analyze Emails

1. Click **Analyzer** in navigation
2. Paste email content in the text area
3. Click **Analyze Email**
4. View results:
   - **Spam/Safe** badge
   - **Confidence score** percentage
   - **Spam & Safe** probabilities
5. Click **Analyze Another** to continue

### 4. View Dashboard

1. Click **Dashboard** in navigation
2. See statistics:
   - Total emails analyzed
   - Spam emails detected
   - Safe emails
   - Spam percentage
3. View charts and recent predictions
4. Click **View All** to see full history

### 5. Check History

1. Click **History** in navigation
2. View all predictions in table format
3. Click any row to see full email text and details
4. Use pagination to navigate through records
5. View timestamps and confidence scores

### 6. Logout

1. Click your username in top right
2. Select **Logout**
3. You'll be redirected to homepage

---

## 📁 Project Structure

```
spam-shield-ai/
│
├── app.py                          # Main Flask application
├── config.py                       # Configuration settings
├── requirements.txt                # Python dependencies
├── README.md                       # This file
│
├── model/
│   ├── train.py                   # Model training script
│   ├── predict.py                 # Prediction module
│   ├── spam_model.pkl             # Trained model (generated)
│   └── vectorizer.pkl             # TF-IDF vectorizer (generated)
│
├── models/
│   ├── user.py                    # User database model
│   └── prediction.py              # Prediction database model
│
├── routes/
│   ├── auth.py                    # Authentication routes
│   ├── main.py                    # Dashboard & main routes
│   └── analyzer.py                # Email analyzer routes
│
├── templates/
│   ├── base.html                  # Base template
│   ├── index.html                 # Landing page
│   ├── login.html                 # Login page
│   ├── register.html              # Registration page
│   ├── dashboard.html             # Dashboard page
│   ├── analyzer.html              # Email analyzer page
│   └── history.html               # Prediction history page
│
├── static/
│   ├── css/
│   │   └── style.css              # Custom styling
│   ├── js/
│   │   └── main.js                # JavaScript functionality
│   └── images/                    # Images folder
│
├── database/
│   └── app.db                     # SQLite database (generated)
│
└── dataset/
    └── emails.csv                 # Training dataset
```

---

## 🛠 Technologies Used

### Backend
- **Flask** - Web framework
- **Flask-SQLAlchemy** - ORM and database
- **Flask-Login** - User authentication
- **SQLite** - Database

### Machine Learning
- **Scikit-Learn** - ML algorithms
- **Pandas** - Data processing
- **NumPy** - Numerical computing

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling
- **JavaScript** - Interactivity
- **Bootstrap 5** - Component library
- **Chart.js** - Data visualization

---

## 📊 Model Architecture

### Training Pipeline

1. **Data Loading**: Load emails.csv with text and labels
2. **Preprocessing**: Convert text to lowercase
3. **Vectorization**: TF-IDF with 5000 max features
4. **Model**: Logistic Regression with balanced weights
5. **Evaluation**: Accuracy, precision, recall, F1-score
6. **Storage**: Save as pickle files

### Prediction Process

1. **Text Input**: User enters email content
2. **Preprocessing**: Clean and normalize text
3. **Vectorization**: Convert using saved vectorizer
4. **Prediction**: Run through trained model
5. **Probability**: Get spam/ham probabilities
6. **Response**: Return prediction and confidence

### Model Performance

```
Accuracy:  0.95 (95%)
Precision: 0.93 (93%)
Recall:    0.93 (93%)
F1-Score:  0.93 (93%)
```

---

## 🔒 Security Considerations

### Implemented
- ✅ Password hashing (Werkzeug)
- ✅ Session management
- ✅ Input validation
- ✅ CSRF tokens
- ✅ SQL injection prevention (SQLAlchemy)
- ✅ XSS protection headers

### Production Checklist
- Change SECRET_KEY in config.py
- Set DEBUG = False
- Use HTTPS in production
- Use strong database password
- Implement rate limiting
- Add CORS headers if needed
- Use environment variables

---

## 📈 Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username VARCHAR(64) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Predictions Table
```sql
CREATE TABLE predictions (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    email_text TEXT NOT NULL,
    is_spam BOOLEAN NOT NULL,
    confidence FLOAT NOT NULL,
    probability_spam FLOAT NOT NULL,
    probability_ham FLOAT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(id)
);
```

---

## 🎯 API Endpoints

### Authentication
- `POST /register` - Register new user
- `POST /login` - Login user
- `GET /logout` - Logout user

### Main
- `GET /` - Landing page
- `GET /dashboard` - User dashboard
- `GET /analyzer` - Email analyzer
- `GET /history` - Prediction history

### API
- `POST /api/analyze` - Analyze email
- `GET /api/dashboard-stats` - Get stats
- `GET /api/prediction/<id>` - Get prediction
- `GET /api/predictions/recent` - Recent predictions

---

## 🧪 Testing the Application

### Test Email Examples

**Spam Examples:**
```
CONGRATULATIONS! You have won $1000000! Click here to claim!
Viagra 100mg tablets only $2 each!
Work from home and make $5000 per week!
```

**Ham Examples:**
```
Hi John, thanks for the meeting yesterday. Looking forward to collaboration.
Please find attached the quarterly report. Let me know if you have questions.
I wanted to follow up on our discussion about the new project.
```

---

## 🐛 Troubleshooting

### Issue: Model not found
```
Error: Model files not found
Solution: Run 'python -m model.train' first
```

### Issue: Port 5000 already in use
```
Solution: Edit app.py and change port to 5001
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Issue: Database locked
```
Solution: Delete database/app.db and restart application
rm database/app.db
python app.py
```

### Issue: Module not found
```
Solution: Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

---

## 📚 Learning Resources

### Flask
- [Flask Official Docs](https://flask.palletsprojects.com/)
- [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/)

### Machine Learning
- [Scikit-Learn](https://scikit-learn.org/)
- [TF-IDF Vectorizer](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html)

### Frontend
- [Bootstrap 5](https://getbootstrap.com/)
- [Chart.js](https://www.chartjs.org/)

---

## 🚀 Deployment

### For Production
1. Change `DEBUG = False` in config.py
2. Generate strong SECRET_KEY
3. Use PostgreSQL instead of SQLite
4. Set up HTTPS with SSL certificate
5. Use gunicorn or uwsgi
6. Deploy on Heroku, AWS, or DigitalOcean

### Heroku Deployment
```bash
# Create Procfile
echo "web: gunicorn app:create_app()" > Procfile

# Create runtime.txt
echo "python-3.10.2" > runtime.txt

# Deploy
heroku create spam-shield-ai
git push heroku main
```

---

## 📝 License

This project is open source and available under the MIT License.

---

## 🤝 Contributing

Contributions are welcome! Feel free to:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

---

## 💡 Future Enhancements

- [ ] Multi-language support
- [ ] Email file upload
- [ ] Advanced analytics dashboard
- [ ] Model versioning
- [ ] A/B testing framework
- [ ] Mobile app
- [ ] API documentation with Swagger
- [ ] Integration with email providers
- [ ] Real-time email monitoring
- [ ] Community model sharing

---

## 📞 Support

For issues and questions:
1. Check the Troubleshooting section
2. Review the code comments
3. Check Flask and Scikit-Learn documentation
4. Create an issue in the repository

---

## ⭐ Show Your Support

If you found this project helpful, please give it a star! It helps other students find quality resources.

---

**Made with ❤️ for Computer Science Students**

---

## 🎓 Educational Value

This project demonstrates:
- **Full-stack development** with Flask
- **Machine learning** in production
- **Database design** with SQLAlchemy
- **User authentication** and security
- **Modern UI/UX** with Bootstrap
- **RESTful API** design
- **Responsive web** design
- **Software architecture** patterns

Perfect for:
- Portfolio projects
- Interview preparation
- Learning Flask & ML
- Understanding web architecture
- Demonstrating full-stack skills

---

**Happy Coding! 🚀**
