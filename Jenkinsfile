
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
                echo 'Running setup.sh...'
                sh 'bash setup.sh'
            }
        }

        stage('Run Tests') {
            steps {
                echo 'Running run_tests.sh...'
                sh 'bash run_tests.sh'
            }
        }
    }

    post {
        success {
            echo 'All tests passed successfully!'
        }
        failure {
            echo 'Pipeline failed. Check the console output.'
        }
    }
}

