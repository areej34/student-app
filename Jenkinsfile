pipeline {
    agent any

    environment {
        APP_IMAGE = "student-app:${BUILD_NUMBER}"
        COMPOSE_PROJECT = "studentapp"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Code Build') {
            steps {
                echo 'Stage 1: Code Build'
                sh 'docker build -t student-app:latest .'
                sh 'docker images | grep student-app'
            }
        }

        stage('Unit Testing') {
            steps {
                echo 'Stage 2: Unit Testing'
                sh 'docker run --rm -v $WORKSPACE:/app -w /app python:3.11-slim sh -c "pip install --no-cache-dir -r requirements.txt && pytest tests/ -v"'
            }
        }

        stage('Containerized Deployment') {
            steps {
                echo 'Stage 3: Containerized Deployment'
                sh 'docker-compose -p studentapp down -v || true'
                sh 'docker-compose -p studentapp up -d --build'
                sh 'sleep 30'
                sh 'docker ps'
            }
        }

        stage('Containerized Selenium Testing') {
            steps {
                echo 'Stage 4: Containerized Selenium Testing'
                sh 'docker rm -f selenium-chrome || true'
                sh 'docker run -d --name selenium-chrome --network studentapp_default -p 4444:4444 --shm-size=2g selenium/standalone-chrome:latest'
                sh 'sleep 15'
                sh 'docker build -t selenium-tests ./selenium-tests'
                sh 'docker run --rm --network studentapp_default -e APP_URL=http://studentapp-web:5000 -e SELENIUM_URL=http://selenium-chrome:4444/wd/hub selenium-tests'
            }
        }
    }

    post {
        always {
            sh 'docker rm -f selenium-chrome || true'
        }
        success {
            echo 'Pipeline finished successfully. App is live on port 5000.'
        }
        failure {
            echo 'Pipeline failed - check the stage logs above.'
        }
    }
}
