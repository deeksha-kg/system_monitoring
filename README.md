# 📊 System Monitoring & Observability Platform (Django)

A real-time system monitoring application built using Django that tracks application performance, network activity, and Nginx traffic. This project simulates a lightweight observability platform similar to Grafana/Prometheus.

---

## 🚀 Features

### 📈 Application Monitoring
- Requests per minute
- Error rate tracking
- Slow endpoint detection
- Top IP tracking
- 24-hour request logs

### 🖥️ System Monitoring (via psutil)
- CPU & memory usage
- Process-level metrics
- Active network connections
- Open ports tracking
- Suspicious IP detection

### 🌐 Nginx Log Monitoring
- Parse Nginx access logs
- Requests per minute
- Top IPs and endpoints
- Traffic insights

### 📊 Dashboard
- Real-time dashboard (auto-refresh)
- API-driven visualization
- JSON-based monitoring panels

---

## 🛠️ Tech Stack

- **Backend:** Django, Django REST Framework  
- **Monitoring:** psutil  
- **Database:** SQLite (dev)  
- **Server:** Gunicorn  
- **Proxy:** Nginx  
- **Deployment:** AWS EC2  
- **Task Scheduling:** Cron Jobs  

---

## 📂 Project Structure


system_monitoring/
├── config/
├── monitoring/
│ ├── models.py
│ ├── views.py
│ ├── urls.py
│ ├── utils.py
│ ├── middleware.py
│ └── management/
├── templates/
│ └── monitoring/
│ └── dashboard.html
├── manage.py
└── requirements.txt


---

## ⚙️ Setup Instructions (Local)

### 1. Clone Repo
```bash
git clone https://github.com/deeksha-kg/system_monitoring.git
cd system_monitoring
2. Create Virtual Environment
python3 -m venv venv
source venv/bin/activate
3. Install Dependencies
pip install -r requirements.txt
4. Run Migrations
python manage.py makemigrations
python manage.py migrate
5. Run Server
python manage.py runserver
🌐 API Endpoints
Endpoint	Description
/api/overall_metrics/	System metrics
/api/requests-per-minute/	Traffic rate
/api/error-rate/	Error percentage
/api/top-ips/	Top client IPs
/api/slow-endpoints/	Slow APIs
/api/nginx_requests_per_minute/	Nginx RPM
/api/active_connections_count/	Active connections
/api/suspicious_ips/	Suspicious activity
🖥️ Dashboard

Access:

http://localhost:8000/api/dashboard/
☁️ Deployment (AWS EC2)
Steps:
Launch Ubuntu EC2 instance
Install dependencies:
sudo apt update
sudo apt install python3-pip python3-venv nginx -y
Clone repo:
git clone https://github.com/deeksha-kg/system_monitoring.git
Setup environment:
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
Run:
python manage.py migrate
gunicorn config.wsgi:application
⏱️ Cron Jobs

Used for background metric collection:

* * * * * python manage.py collect_metrics
* * * * * python manage.py parse_nginx_logs
0 * * * * python manage.py cleanup_request
0 * * * * python manage.py cleanup_nginx_logs
