# Quick Start Guide - Spam Shield AI

## 🚀 Quick Setup (5 minutes)

### Step 1: Navigate to Project
```bash
cd ~/Desktop/spam-shield-ai
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Train Model (Already Done ✓)
The model has been trained! Files are ready:
- ✓ `model/spam_model.pkl` - Trained classifier
- ✓ `model/vectorizer.pkl` - TF-IDF vectorizer

### Step 4: Run Application
```bash
python app.py
```

### Step 5: Access in Browser
```
http://localhost:5000
```

---

## 📊 Model Performance

```
Accuracy:  90.48%
Precision: 83.33%
Recall:    100%
F1-Score:  90.91%
```

---

## 🎯 Test Account

Create a new account with any username/password, or use test credentials after registering.

### Test Emails to Try:

**Spam Examples:**
```
CONGRATULATIONS! You have won $1000000! Click here to claim immediately!
Viagra 100mg tablets only $2 each!
Work from home and make $5000 per week!
```

**Safe Examples:**
```
Hi, thanks for the meeting yesterday. Looking forward to our collaboration.
Please find attached the quarterly report for review.
I wanted to follow up on our discussion about the new project.
```

---

## 📁 Project Structure

```
spam-shield-ai/
├── app.py                          # Main Flask application
├── config.py                       # Configuration
├── requirements.txt                # Dependencies
├── README.md                       # Full documentation
│
├── model/
│   ├── train.py                   # Training script
│   ├── predict.py                 # Prediction module
│   ├── spam_model.pkl             # ✓ Trained model
│   └── vectorizer.pkl             # ✓ TF-IDF vectorizer
│
├── models/
│   ├── user.py                    # User model
│   └── prediction.py              # Prediction model
│
├── routes/
│   ├── auth.py                    # Auth routes
│   ├── main.py                    # Dashboard routes
│   └── analyzer.py                # Analyzer routes
│
├── templates/
│   ├── base.html                  # Base template
│   ├── index.html                 # Landing page
│   ├── login.html                 # Login
│   ├── register.html              # Registration
│   ├── dashboard.html             # Dashboard
│   ├── analyzer.html              # Analyzer
│   └── history.html               # History
│
├── static/
│   ├── css/style.css              # Styling
│   └── js/main.js                 # JavaScript
│
├── dataset/
│   └── emails.csv                 # Training data
│
└── database/
    └── app.db                     # SQLite (created on first run)
```

---

## 🎨 Features Overview

### 1. **Landing Page** (`/`)
- Hero section with CTAs
- Feature highlights
- How it works
- Call-to-action

### 2. **Authentication** 
- Register: Username, email, password
- Login: Secure session management
- Logout: Clean session termination

### 3. **Dashboard** (`/dashboard`)
- Statistics cards
- Pie & bar charts
- Recent predictions
- Quick analytics

### 4. **Analyzer** (`/analyzer`)
- Email text input
- Real-time predictions
- Confidence scores
- Probability breakdown

### 5. **History** (`/history`)
- Prediction records
- Expandable details
- Pagination
- Sortable data

---

## 🔐 Default Accounts

No default accounts. Create your own account on first access.

Test with any:
- Username: (3-64 chars)
- Email: (valid format)
- Password: (6+ chars)

---

## 🛠 Troubleshooting

### Port Already in Use
Edit `app.py` line 74:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Database Issues
```bash
rm database/app.db
python app.py
```

### Module Not Found
```bash
pip install -r requirements.txt
```

### Model Not Found
```bash
python -m model.train
```

---

## 📝 API Endpoints

### Auth
- `POST /register` - Create account
- `POST /login` - Login
- `GET /logout` - Logout

### Pages
- `GET /` - Landing page
- `GET /dashboard` - Dashboard
- `GET /analyzer` - Analyzer
- `GET /history` - History

### API
- `POST /api/analyze` - Analyze email
- `GET /api/dashboard-stats` - Stats
- `GET /api/prediction/<id>` - Get prediction
- `GET /api/predictions/recent` - Recent

---

## 💻 Technology Stack

**Backend:**
- Flask 2.3.3
- Flask-SQLAlchemy 3.0.5
- Flask-Login 0.6.2

**ML:**
- Scikit-Learn 1.3.1
- Pandas 2.0.3
- NumPy 1.24.3

**Frontend:**
- HTML5, CSS3, JavaScript
- Bootstrap 5
- Chart.js

**Database:**
- SQLite

---

## 📞 Support

### Check These First:
1. README.md - Full documentation
2. Troubleshooting section above
3. Code comments in files

### Common Issues:
- Port 5000 in use? → Change port
- Module errors? → Run `pip install -r requirements.txt`
- Database error? → Delete `database/app.db`

---

## 🎓 Learning Path

1. **Understand Structure** - Read README.md
2. **Review Code** - Check routes/, models/, templates/
3. **Explore ML** - Look at model/train.py and model/predict.py
4. **Test Features** - Register and use the application
5. **Customize** - Modify templates, add features

---

## ✨ Key Features to Highlight on Portfolio

✅ Full-stack web application
✅ Machine learning integration
✅ Real-time predictions
✅ User authentication
✅ Responsive design
✅ Database persistence
✅ RESTful API
✅ Modern UI/UX
✅ Production-ready code
✅ Complete documentation

---

**Happy coding! 🚀**

For detailed documentation, see [README.md](README.md)
