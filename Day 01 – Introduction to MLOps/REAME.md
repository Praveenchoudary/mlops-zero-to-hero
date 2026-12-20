# Day 01 – Introduction to MLOps

## 1. What is MLOps?

<img width="720" height="286" alt="image" src="https://github.com/user-attachments/assets/b2378657-e193-464d-b5bf-99dc9339d426" />

MLOps stands for **Machine Learning Operations**.

MLOps is a combination of Machine Learning (ML), DevOps, and Data Engineering practices. It focuses on automating and managing the complete Machine Learning lifecycle, from data preparation and model training to deployment, monitoring, and retraining.

In simple terms, MLOps helps us take a Machine Learning model developed by a Data Scientist and deploy it into a production environment reliably, just like we deploy applications using DevOps practices.

## 2. Why Do We Need MLOps?

Consider a real-world scenario:

A company develops a Machine Learning model to predict customer demand.

The model works successfully on a developer's laptop. However, the company needs to deploy that model into production.

Some important questions arise:

- How do we deploy the ML model into production?
- How do we automate model training?
- How do we manage different model versions?
- How do we monitor model performance?
- How do we identify inaccurate predictions?
- How do we retrain and redeploy the model?

MLOps provides processes and tools to manage these challenges.

## 3. MLOps Lifecycle

The MLOps lifecycle consists of the following stages:

### Step 1: Data Collection
Collect data from different sources such as databases, APIs, files, and applications.

### Step 2: Data Preparation
Clean, validate, transform, and preprocess the collected data before training.

### Step 3: Model Training
Use machine learning algorithms and prepared datasets to train the model.

### Step 4: Model Evaluation
Evaluate the trained model based on accuracy, precision, recall, and other performance metrics.

### Step 5: Model Versioning
Maintain different versions of trained models to track changes and manage releases.

### Step 6: Model Deployment
Deploy the trained model into production using Docker, Kubernetes, or cloud platforms.

### Step 7: Model Monitoring
Monitor model performance, prediction accuracy, latency, infrastructure utilization, and data drift.

### Step 8: Model Retraining
Retrain the model when new data becomes available or model performance degrades.

## 4. Difference Between DevOps and MLOps

| DevOps | MLOps |
|---|---|
| Focuses on application lifecycle | Focuses on ML model lifecycle |
| Deploys application code | Deploys trained ML models |
| Manages code versions | Manages code, data, and model versions |
| Application testing | Model evaluation and testing |
| Application monitoring | Model and infrastructure monitoring |
| Application updates | Model retraining and redeployment |

## 5. Common MLOps Tools

| Category | Tools |
|---|---|
| Programming | Python |
| ML Frameworks | TensorFlow, PyTorch, Scikit-learn |
| Experiment Tracking | MLflow, Weights & Biases |
| Data Versioning | DVC |
| Pipeline Orchestration | Kubeflow, Apache Airflow |
| Containerization | Docker |
| Container Orchestration | Kubernetes |
| CI/CD | Jenkins, GitHub Actions |
| Model Serving | KServe, BentoML |
| Monitoring | Prometheus, Grafana |
| Cloud Platforms | AWS SageMaker, Azure ML, Google Vertex AI |

## 6. How DevOps Fits into MLOps

DevOps practices play an important role in MLOps.

For example:

1. Developers maintain ML code in GitHub.
2. Jenkins or GitHub Actions automates the pipeline.
3. MLflow tracks experiments and manages model versions.
4. Docker packages the model and its dependencies.
5. Kubernetes deploys the model into production.
6. Prometheus and Grafana monitor the deployment.
7. Automated pipelines help retrain and redeploy models.

## 7. Real-World MLOps Architecture

GitHub → Jenkins / GitHub Actions → Model Training → MLflow → Docker → Kubernetes → Model Serving → Prometheus / Grafana

This workflow helps automate the ML model lifecycle and maintain reliable production deployments.

## 8. Key Takeaways

- MLOps stands for Machine Learning Operations.
- MLOps combines Machine Learning and DevOps practices.
- It automates the ML model lifecycle.
- It helps manage model training, versioning, deployment, and monitoring.
- Docker, Kubernetes, Jenkins, MLflow, and Prometheus are commonly used tools.
- MLOps helps organizations deploy and maintain ML models reliably in production.

