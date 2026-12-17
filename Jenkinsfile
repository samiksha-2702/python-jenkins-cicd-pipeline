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
                sh '''
                    bash -o pipefail -c 'bash run_tests.sh 2>&1 | tee python-test.log'
                    bash validate_logs.sh python-test.log
                '''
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
                sh '''
                    bash -o pipefail -c 'docker run --rm python-cicd-task-manager 2>&1 | tee docker-test.log'
                    bash validate_logs.sh docker-test.log
                '''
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
