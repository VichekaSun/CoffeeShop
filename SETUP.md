# Coffee Shop POS - Complete Setup Guide

**For Complete Beginners** - Follow this guide from start to finish to get your system up and running.

---

## Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [Required Software & Libraries](#required-software--libraries)
4. [Files You Must Create](#files-you-must-create)
5. [Step-by-Step Setup](#step-by-step-setup)
6. [Starting the Application](#starting-the-application)
7. [First Login & Security](#first-login--security)
8. [Troubleshooting](#troubleshooting)
9. [Verification Checklist](#verification-checklist)
10. [Next Steps](#next-steps)

---

## Overview

The **Coffee Shop Cashier Management System** is a complete Point-of-Sale (POS) application for managing orders, products, and sales.

### What's Included
- ✅ User Authentication (Admin/Cashier roles)
- ✅ Product Management & Inventory
- ✅ Order Processing (POS Interface)
- ✅ Receipt Generation
- ✅ Sales Reporting & Analytics
- ✅ User Management (Admin only)

### Technology Stack
- **Backend:** Python 3.8+, Flask 3.0, SQLAlchemy ORM
- **Frontend:** React 18.3, Bootstrap 5, Vite
- **Database:** MySQL 8.0+
- **Authentication:** Session-based (no JWT)

---

## Prerequisites

### 1. Check Python Installation

**What you need:** Python 3.8 or higher

**To verify (Windows, macOS, Linux):**
```bash
python --version
```

**If not installed:** Download from https://www.python.org/downloads/
- ⚠️ **Important:** Check "Add Python to PATH" during installation

### 2. Check Node.js Installation

**What you need:** Node.js 16+ (comes with npm - Node Package Manager)

**To verify:**
```bash
node --version
npm --version
```

**If not installed:** Download from https://nodejs.org/
- ⚠️ **Important:** Use LTS (Long-Term Support) version

### 3. Check MySQL Installation

**What you need:** MySQL Server 8.0+

**To verify:**
```bash
mysql --version
```

**If not installed:** 
- **Windows:** Download from https://dev.mysql.com/downloads/installer/
- **macOS:** Use Homebrew: `brew install mysql`
- **Linux:** Use package manager: `sudo apt-get install mysql-server`

---

## Required Software & Libraries

### Backend Dependencies (Python)

These will be installed automatically from `requirements.txt`:

| Package | Version | Purpose |
|---------|---------|---------|
| Flask | 3.0+ | Web framework |
| SQLAlchemy | 2.0+ | Database ORM |
| PyMySQL | Latest | MySQL connector |
| Flask-CORS | Latest | Cross-origin requests |
| python-dotenv | Latest | Environment variables |
| Werkzeug | Latest | Security utilities |

### Frontend Dependencies (Node)

These will be installed automatically from `package.json`:

| Package | Version | Purpose |
|---------|---------|---------|
| React | 18.3+ | UI framework |
| React Router | 6+ | Navigation |
| Bootstrap | 5.3+ | UI components |
| React Bootstrap | Latest | Bootstrap for React |
| Axios | Latest | API calls |
| React Toastify | Latest | Notifications |
| React Icons | Latest | Icons library |

### System Dependencies

| Software | Version | Purpose |
|----------|---------|---------|
| Python | 3.8+ | Backend runtime |
| Node.js | 16+ | Frontend runtime |
| npm | 7+ | Package manager |
| MySQL | 8.0+ | Database |
| Git | Latest | Version control (optional) |

---

## Files You Must Create

**These directories/files do NOT exist in the GitHub repository - you must create them:**

### 1. Backend Environment File

**File:** `backend/.env`

This file stores your sensitive database credentials. It's NOT in GitHub for security.

**How to create:**
1. Copy `backend/env_template.txt` to create `.env`
2. In `backend/` folder, look for `env_template.txt`
3. Create a new file named `.env` (exactly this name)
4. Copy the content from `env_template.txt` into your new `.env` file
5. Edit `.env` and replace `your_mysql_password` with your actual MySQL password

**Example `.env` content:**
```env
FLASK_APP=run.py
FLASK_ENV=development
SECRET_KEY=your-secret-key-change-in-production
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=coffee_shop_db
JWT_SECRET_KEY=jwt-secret-key-change-in-production
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
TAX_RATE=0.05
```

⚠️ **Replace:** `your_mysql_password` with your actual MySQL password

### 2. Backend Virtual Environment

**Directory:** `backend/venv/`

This is created automatically when you run: `python -m venv venv`

- ❌ Don't create manually - the command does it
- ✅ Will be created in Step 1 of backend setup

### 3. Frontend Node Modules

**Directory:** `frontend/node_modules/`

This is created automatically when you run: `npm install`

- ❌ Don't create manually - npm does it
- ✅ Will be created in Step 1 of frontend setup

---

## Step-by-Step Setup

### PHASE 1: Database Setup (5 minutes)

#### Step 1a: Start MySQL Service

**Windows:**
- Open "Services" app (search: "Services")
- Look for "MySQL80" (or MySQL57, depending on version)
- Right-click → "Start" (if not already running)

**macOS:**
```bash
brew services start mysql
```

**Linux:**
```bash
sudo systemctl start mysql
sudo systemctl enable mysql
```

#### Step 1b: Create the Database

**Windows/macOS/Linux:**

Open MySQL command line:
```bash
mysql -u root -p
```

You'll be prompted for password. Enter your MySQL root password.

Once inside MySQL, create the database:
```sql
CREATE DATABASE coffee_shop_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Verify it was created:
```sql
SHOW DATABASES;
```

You should see `coffee_shop_db` in the list.

Exit MySQL:
```sql
EXIT;
```

**Expected Output:**
```
MySQL [localhost] > CREATE DATABASE coffee_shop_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
Query OK, 1 row affected (0.05 sec)
```

---

### PHASE 2: Backend Setup (10 minutes)

**Location:** `backend/` folder

#### Step 2a: Open Terminal & Navigate

```bash
cd coffeeShopPOS/backend
```

Verify you're in the right place:
- ✅ You should see files: `run.py`, `requirements.txt`, `config.py`
- ✅ You should see folders: `app/`, `migrations/`

#### Step 2b: Create Virtual Environment

**What is a venv?** A virtual environment isolates Python packages for this project.

```bash
python -m venv venv
```

This creates a `venv/` folder (may take 30 seconds).

#### Step 2c: Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

**Expected Output:**
- Your terminal prompt now shows `(venv)` at the beginning
- Example: `(venv) C:\Users\YourName\Desktop\coffeeShopPOS\backend>`

#### Step 2d: Install Python Dependencies

Upgrade pip first:
```bash
pip install --upgrade pip
```

Then install all dependencies:
```bash
pip install -r requirements.txt
```

This installs Flask, SQLAlchemy, PyMySQL, and other packages (takes 2-3 minutes).

**Expected Output:**
```
Successfully installed flask-3.0.0 sqlalchemy-2.0.0 pymysql-1.1.0 ... (and more)
```

#### Step 2e: Create & Configure .env File

**Create the .env file:**

In the `backend/` folder:
1. Find the file `env_template.txt`
2. Copy it: Create a new file named `.env` in the same folder
3. Open `.env` in a text editor
4. Replace `your_mysql_password` with your actual MySQL root password
5. Save the file

**File location:** `backend/.env`

**Example content after editing:**
```env
DB_PASSWORD=MyActualMySQLPassword123
```

#### Step 2f: Initialize the Database

This creates all tables and sample data:

```bash
python init_db.py
```

**Expected Output:**
```
✓ Database tables created
✓ Created categories...
  ✓ Created category: Hot Coffee
  ✓ Created category: Cold Coffee
  ...
✓ Created users...
  ✓ Created user: admin (ADMIN)
  ✓ Created user: cashier (CASHIER)
✓ Created products...
  ✓ Created product: Espresso
  ...
✓ Database initialized successfully!

Default login credentials:
  Admin:   username=admin, password=admin123
  Cashier: username=cashier, password=cashier123
```

If you see errors, check:
- MySQL service is running
- `.env` file exists and password is correct
- Database `coffee_shop_db` was created

#### Step 2g: Test Backend Server

```bash
python run.py
```

**Expected Output:**
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
 * Restarting with reloader
 * Debugger is active!
 * Debugger PIN: 123-456-789
```

✅ Backend is running! **Keep this terminal open.**

---

### PHASE 3: Frontend Setup (5 minutes)

**Location:** `frontend/` folder

#### Step 3a: Open NEW Terminal Window

**Important:** Open a SECOND terminal window - keep the backend running in the first one.

#### Step 3b: Navigate to Frontend

```bash
cd coffeeShopPOS/frontend
```

Verify you're in the right place:
- ✅ You should see files: `package.json`, `vite.config.js`, `index.html`
- ✅ You should see folders: `src/`, `public/`

#### Step 3c: Install Node Packages

```bash
npm install
```

This installs React, Bootstrap, Axios, and other libraries (takes 2-5 minutes).

**Expected Output:**
```
added XXX packages in XXX seconds
```

---

### PHASE 4: Start Both Servers (2 minutes)

Now you have two terminal windows open.

#### Terminal 1 - Backend (should already be running):

Shows:
```
 * Running on http://0.0.0.0:5000
```

If not running, from `backend/` folder:
```bash
venv\Scripts\activate    # Windows
python run.py
```

#### Terminal 2 - Frontend:

From `frontend/` folder:
```bash
npm start
```

**Expected Output:**
```
VITE vX.X.X  build 123
  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
```

✅ **Both servers are now running!**

---

## Starting the Application

### Quick Start Each Time

**Terminal 1 (Backend):**
```bash
cd coffeeShopPOS/backend
venv\Scripts\activate       # Windows only
python run.py
```

**Terminal 2 (Frontend):**
```bash
cd coffeeShopPOS/frontend
npm start
```

### Using Startup Scripts (Faster)

After initial setup, you can use these scripts:

**Windows:**
1. Double-click: `start_backend.bat`
2. Double-click: `start_frontend.bat` (in new window)

**macOS/Linux:**
```bash
chmod +x start_backend.sh start_frontend.sh
./start_backend.sh      # Terminal 1
./start_frontend.sh     # Terminal 2 (new window)
```

### Access the Application

1. **Open your browser**
2. **Go to:** http://localhost:3000
3. **You should see the Login page**

---

## First Login & Security

### Step 1: Login

**Open:** http://localhost:3000

**Login as Admin:**
- Username: `admin`
- Password: `admin123`

Click "Login" → You should see the dashboard!

### Step 2: Change Default Passwords (IMPORTANT!)

⚠️ **This is a security priority!**

1. Go to **Users** page (admin only)
2. Click **Edit** on the admin user
3. Change password to something secure
4. Click **Update**
5. Repeat for cashier user
6. Logout and login with new password to verify

### Step 3: Optional - Add Your Products

1. Go to **Products** page
2. Click **Add Product**
3. Fill in:
   - Product Name (e.g., "Cappuccino")
   - SKU (product code)
   - Category (select from dropdown)
   - Price (customer price)
   - Cost Price (what you pay)
   - Stock Quantity
4. Click **Create**

---

## Troubleshooting

### Backend Issues

#### Error: "ModuleNotFoundError: No module named 'flask'"

**Solution:**
```bash
cd backend
venv\Scripts\activate          # Make sure venv is activated
pip install -r requirements.txt
```

#### Error: "Can't connect to MySQL"

**Solutions:**
1. Ensure MySQL service is running (check Services)
2. Check `.env` file has correct password
3. Test MySQL:
   ```bash
   mysql -u root -p
   ```
4. If password wrong, edit `backend/.env` and fix the password

#### Error: "Database 'coffee_shop_db' doesn't exist"

**Solution:**
```sql
mysql -u root -p
CREATE DATABASE coffee_shop_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EXIT;
```

#### Error: "Port 5000 already in use"

**Solution:**
1. Find what's using port 5000
2. Stop that application
3. Or change port in `backend/run.py` (line with `app.run()`)

#### Backend runs but can't login

**Check:**
- Is database initialized? `python init_db.py`
- Is backend server running on port 5000?
- Can you access http://localhost:5000 in browser?

### Frontend Issues

#### Error: "npm: command not found"

**Solution:**
- Node.js/npm not installed correctly
- Download from https://nodejs.org/
- Verify: `npm --version`
- Restart terminal after installation

#### Error: "Module not found"

**Solution:**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

#### Error: "Port 3000 already in use"

**Solution:**
1. Stop the application using port 3000
2. Or change port in `vite.config.js`

#### Cannot connect to backend / "Cannot GET /api/..."

**Check:**
- Backend server is running on port 5000
- In `frontend/src/services/api.js`, verify URL is `http://localhost:5000`
- CORS is enabled in backend

### Database Issues

#### Error: "Access denied for user 'root'"

**Solution:**
1. Check MySQL password in `.env`
2. Test MySQL directly:
   ```bash
   mysql -u root -p
   ```
3. If wrong, update `.env` file

#### Tables don't exist

**Solution:**
```bash
cd backend
python init_db.py
```

---

## Verification Checklist

**Prerequisites:**
- [ ] Python 3.8+ installed and verified
- [ ] Node.js 16+ installed and verified
- [ ] MySQL 8.0+ installed, running, and verified

**Database:**
- [ ] MySQL service started
- [ ] Database `coffee_shop_db` created
- [ ] Can connect to MySQL with: `mysql -u root -p`

**Backend Setup:**
- [ ] Navigated to `backend/` folder
- [ ] Virtual environment created: `python -m venv venv`
- [ ] Virtual environment activated (see `(venv)` in prompt)
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] `.env` file created in `backend/` folder
- [ ] `.env` file has correct MySQL password
- [ ] Database initialized: `python init_db.py` (no errors)
- [ ] Backend server started: `python run.py` (shows port 5000)

**Frontend Setup:**
- [ ] Navigated to `frontend/` folder in NEW terminal
- [ ] Dependencies installed: `npm install` (no errors)
- [ ] Frontend server started: `npm start` (shows port 3000)

**Application Testing:**
- [ ] Browser opens http://localhost:3000 successfully
- [ ] Login page appears
- [ ] Can login as admin with credentials: `admin` / `admin123`
- [ ] Dashboard/POS page loads after login
- [ ] Navigation menu is visible
- [ ] Products are visible in POS page
- [ ] Can add products to cart
- [ ] Can create an order
- [ ] Receipt displays successfully

**Post-Installation:**
- [ ] Changed admin password
- [ ] Changed cashier password
- [ ] Tested login with new passwords
- [ ] Verified both servers still running without errors

---

## Next Steps

### Immediate (Today)

1. ✅ Complete setup checklist above
2. ✅ Change default passwords (security)
3. ✅ Test POS functionality with sample order

### Short Term (This Week)

1. Add your actual products (Products page)
2. Organize products into categories
3. Set stock quantities
4. Train staff on POS usage
5. Set up backup routine

### Long Term (Ongoing)

1. Monitor sales reports (Reports page)
2. Regularly backup database
3. Update products and prices
4. Monitor inventory levels
5. Review user activity (Admin page)

---

## Quick Command Reference

### Start Backend

**Windows:**
```bash
cd backend
venv\Scripts\activate
python run.py
```

**macOS/Linux:**
```bash
cd backend
source venv/bin/activate
python run.py
```

### Start Frontend

```bash
cd frontend
npm start
```

### Database Commands

**Login to MySQL:**
```bash
mysql -u root -p
```

**Backup database:**
```bash
mysqldump -u root -p coffee_shop_db > backup.sql
```

**Restore database:**
```bash
mysql -u root -p coffee_shop_db < backup.sql
```

### Common Fixes

**Reset virtual environment:**
```bash
cd backend
rm -rf venv
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**Reset frontend packages:**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

**Reinitialize database:**
```bash
cd backend
python init_db.py
```

---

## System Requirements Summary

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| Python | 3.8 | 3.10+ |
| Node.js | 16 | 18+ LTS |
| MySQL | 8.0 | 8.0+ |
| RAM | 2GB | 4GB |
| Disk Space | 1GB | 2GB |
| Internet | Optional | For initial setup |

---

## Support & Additional Resources

### Advanced Setup (If You Encounter Issues)

These are detailed reference guides for specific issues:

- **MySQL Issues:** See `docs/SETUP_DATABASE.md` for detailed MySQL setup, troubleshooting, and backup procedures
- **Manual Setup Reference:** See `docs/MANUAL_SETUP.md` for alternative setup methods and detailed step-by-step instructions

### Quick Links

- **Startup Scripts:** Use `start_backend.bat`/`start_backend.sh` and `start_frontend.bat`/`start_frontend.sh` after initial setup
- **Test Script:** Run `test_login.py` to verify system is working

---

## Success Indicators

✅ You've completed setup when:
- Both terminal windows show servers running without errors
- Backend accessible at http://localhost:5000
- Frontend accessible at http://localhost:3000
- Can login successfully with credentials
- POS dashboard displays products
- Can create orders successfully
- Changed default passwords

---

## Summary of Files Created During Setup

**You create these during setup:**
- `backend/.env` - Your database credentials
- `backend/venv/` - Python virtual environment (created by command)
- `frontend/node_modules/` - JavaScript packages (created by npm)

**Already in repository (don't create):**
- `backend/requirements.txt` - Python dependencies list
- `frontend/package.json` - JavaScript dependencies list
- `env_template.txt` - Template for `.env` file

---

**Version:** 1.0.0  
**Last Updated:** December 2024  
**Status:** ✅ Complete Setup Guide

Start with the [Prerequisites](#prerequisites) section and follow each phase carefully. You'll have a working system in 30 minutes!

Good luck! ☕
