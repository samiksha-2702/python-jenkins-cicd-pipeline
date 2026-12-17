# Python CI/CD Automation Using Jenkins

A Python-based task management application demonstrating automated testing and CI/CD pipeline integration using Jenkins, GitHub, Docker, and Linux shell scripting.

## Project Overview

This project demonstrates how to automate the testing and containerization of a Python application through a Jenkins CI/CD pipeline.

Whenever the pipeline runs, Jenkins checks out the source code, sets up the Python environment, executes automated tests, builds a Docker image, runs tests inside the container, and validates the test logs.

## Technologies Used

- **Language:** Python 3
- **Testing:** Pytest
- **CI/CD:** Jenkins
- **Containerization:** Docker
- **Version Control:** Git and GitHub
- **Operating System:** Linux (Ubuntu on WSL2)
- **Scripting:** Bash

## Project Structure

```text
python-jenkins-cicd-pipeline/
│
├── tests/
│   └── test_task_manager.py
│
├── .gitignore
├── Dockerfile
├── Jenkinsfile
├── README.md
├── requirements.txt
├── run_tests.sh
├── setup.sh
├── task_manager.py
└── validate_logs.sh
```

## CI/CD Pipeline Workflow

1. **Checkout:** Jenkins retrieves source code from GitHub.
2. **Setup Python:** Creates a virtual environment and installs dependencies.
3. **Run Tests:** Executes automated unit tests using Pytest.
4. **Docker Build:** Builds a Docker image containing the application and test dependencies.
5. **Docker Test:** Runs automated tests inside the Docker container.
6. **Log Validation:** Checks test logs for failures and verifies that a successful Pytest summary exists.

## Setup and Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/samiksha-2702/python-jenkins-cicd-pipeline.git
cd python-jenkins-cicd-pipeline
```

### 2. Set up the Python environment

```bash
bash setup.sh
```

### 3. Run automated tests

```bash
bash run_tests.sh
```

### 4. Build the Docker image

```bash
docker build -t python-cicd-task-manager .
```

### 5. Run tests inside Docker

```bash
docker run --rm python-cicd-task-manager
```

## Log Validation

Capture test output and validate it using the Bash script:

```bash
bash -o pipefail -c 'bash run_tests.sh 2>&1 | tee python-test.log'
bash validate_logs.sh python-test.log
```

For Docker test logs:

```bash
bash -o pipefail -c 'docker run --rm python-cicd-task-manager 2>&1 | tee docker-test.log'
bash validate_logs.sh docker-test.log
```

## Jenkins Configuration

1. Install and configure Jenkins.
2. Create a Pipeline job.
3. Select **Pipeline script from SCM**.
4. Choose Git as the source control system.
5. Provide the GitHub repository URL.
6. Set the branch to `*/main`.
7. Set the script path to `Jenkinsfile`.
8. Run the pipeline and inspect the console output.

## Test Results

The application currently contains six automated unit tests covering:

- Adding tasks.
- Rejecting empty task titles.
- Completing tasks.
- Retrieving tasks.
- Deleting tasks.
- Handling operations on nonexistent tasks.

All six tests have passed locally and inside the Docker container.

## Learning Outcomes

- Understanding CI/CD pipeline fundamentals.
- Configuring Jenkins declarative pipelines.
- Automating Python testing with Pytest.
- Using Docker for containerized testing.
- Writing Bash scripts for environment setup, test execution, and log validation.
- Integrating GitHub with Jenkins.

## Author

**Samiksha Apake**

GitHub: https://github.com/samiksha-2702
