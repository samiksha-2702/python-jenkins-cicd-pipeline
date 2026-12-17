pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out source code...'
                checkout scm
            }
        }

        stage('Setup Python') {
            steps {
                echo 'Setting up Python environment...'
                sh 'bash setup.sh'
            }
        }

        stage('Run Tests') {
            steps {
                echo 'Running Python tests...'
                sh 'bash run_tests.sh'
            }
        }

        stage('Docker Build') {
            steps {
                echo 'Building Docker image...'
                sh 'docker build -t python-cicd-task-manager .'
            }
        }

        stage('Docker Test') {
            steps {
                echo 'Running tests inside Docker container...'
                sh 'docker run --rm python-cicd-task-manager'
            }
        }
    }

    post {
        success {
            echo 'All pipeline stages completed successfully!'
        }
        failure {
            echo 'Pipeline failed. Check the console output.'
        }
    }
}
