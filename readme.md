# MGNREGA District Viewer (MySQL + FastAPI)
## Quickstart (Ubuntu)
1. Install system packages:
 sudo apt update && sudo apt install python3-pip python3-venv mysql-server
nginx
2. Configure MySQL (run mysql_secure_installation) and create DB/user:
 sudo mysql -u root -p
 CREATE DATABASE mgnrega CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
 CREATE USER 'mgnrega'@'localhost' IDENTIFIED BY 'password';
 GRANT ALL PRIVILEGES ON mgnrega.* TO 'mgnrega'@'localhost';
 FLUSH PRIVILEGES;
3. Clone repo, create venv and install deps:
9
 python3 -m venv venv
 source venv/bin/activate
 pip install -r requirements.txt
4. Create `.env` (use .env.example) and set API_URL & DATABASE_URL
5. Create DB tables (auto):
 python -c "from app import models; from app.database import engine;
models.Base.metadata.create_all(bind=engine)"
6. Run fetcher once to populate data:
 python fetcher/fetch_mgnrega.py
7. Start server:
 ./start.sh
8. Point nginx to the project (see nginx/mgnrega.nginx) and reload nginx.
9. Set up cron/systemd to run fetcher every 6 hours