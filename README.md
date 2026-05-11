# Student Records App - CI/CD with Jenkins, Docker, Selenium

CSE483 Assignment 3 - sample web application demonstrating an end-to-end
CI/CD pipeline running on AWS EC2.

## Tech Stack
- **Backend:** Python 3.11 + Flask
- **Database:** MySQL 8.0
- **Unit tests:** pytest
- **E2E tests:** Selenium (standalone-chrome)
- **CI/CD:** Jenkins + Docker + Docker Compose
- **Host:** AWS EC2 (Ubuntu 22.04)

## Project Layout
```
student-app/
|-- app.py                       # Flask web app
|-- requirements.txt             # Python deps
|-- Dockerfile                   # builds the web app image
|-- docker-compose.yml           # web + db deployment
|-- Jenkinsfile                  # 4-stage CI/CD pipeline
|-- tests/
|   `-- test_app.py              # pytest unit tests
`-- selenium-tests/
    |-- test_selenium.py         # 2 Selenium tests
    `-- Dockerfile               # builds the selenium test image
```

## Pipeline Stages
1. **Code Build** - `docker build` produces the web-app image.
2. **Unit Testing** - pytest runs inside a throwaway Python container.
3. **Containerized Deployment** - `docker-compose up -d` brings up MySQL + the web app.
4. **Containerized Selenium Testing** - Selenium-Chrome + tests container hit the deployed app.

## How to Run Locally (optional sanity check)
```bash
docker-compose up --build
# visit http://localhost:5000
```

## How to Run in Jenkins
The Jenkinsfile triggers automatically on every `git push` to `main` via a
GitHub webhook pointed at `http://<EC2-IP>:8080/github-webhook/`.
