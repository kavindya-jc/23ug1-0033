# CCS3308 – Assignment 1
**Registration Number:** 23ug1-0033  
**Repository:** https://github.com/kavindya-jc/23ug1-0033  

---

## 1) Deployment Requirements
- **Docker** (tested with Docker Engine 24+)  
- **Docker Compose** (v2+, usually included with Docker Desktop / recent Docker Engine)  
- **OS**: Ubuntu 22.04+ (works on Linux/macOS/Windows with Docker)  

Verify installation:
```bash
docker --version
docker compose version
2) Application Description
This project deploys a two-service web application:

web (Flask) – Simple Python Flask app with routes to insert and read messages.

db (MySQL) – Relational database for persistent storage.

At least one service maintains state via a named volume (db_data) so data persists across restarts.

3) Network and Volume Details
Network: Docker Compose automatically creates a default network so web can talk to db using the hostname db.

Named Volume: db_data → mounted at /var/lib/mysql in the MySQL container to persist database files across restarts.

4) Container Configuration
web (Flask)
Build Context: ./web using Dockerfile

Port: 5000:5000

Environment Variables:

DB_HOST=db

DB_USER=root

DB_PASSWORD=secret

DB_NAME=myappdb

db (MySQL 8.0)
Image: mysql:8.0

Port: 3306:3306

Environment Variables:

MYSQL_ROOT_PASSWORD=secret

MYSQL_DATABASE=myappdb

Volume: db_data:/var/lib/mysql

5) Container List and Roles
myapp-web: Serves HTTP on port 5000, provides endpoints:

/ → health/info

/add → creates table (if needed) and inserts a sample row

/show → returns inserted rows as JSON

myapp-db: Stores data; persists via db_data volume.

6) Instructions
Prepare (build images)
./prepare-app.sh

Run (start all services)
./start-app.sh
# The app will be available at http://localhost:5000

Pause/Stop (preserve data)
./stop-app.sh

Delete All Resources (including volumes & images)
⚠️ This removes containers, network, images, and volumes.
./remove-app.sh

Access in a Browser
Open: http://localhost:5000/ → shows “Flask + MySQL App”

http://localhost:5000/add → inserts a row into MySQL

http://localhost:5000/show → lists stored messages

7) Example Workflow

# Create application resources
./prepare-app.sh

# Run the application
./start-app.sh
# The app is available at http://localhost:5000

# Interact in a browser:
#   /           -> health/info
#   /add        -> insert sample row
#   /show       -> view rows

# Pause the application
./stop-app.sh

# Delete all application resources
./remove-app.sh
