# Day 03 – MLOps Lifecycle 

# 1. Introduction to MLOps Lifecycle

<img width="1774" height="887" alt="image" src="https://github.com/user-attachments/assets/67563aef-34a8-4f13-bdc6-67bc3d5329a2" />

## What Is the MLOps Lifecycle?

The MLOps Lifecycle is a continuous process used to develop, train, test, deploy, monitor, and maintain Machine Learning models in production environments.

In traditional software development, developers write application code, test it, build it, and deploy it.

But in Machine Learning, deploying an application is not enough. We also need to manage the data used for training, the trained model, model performance, and changes in real-world data.

For example, imagine a company develops a Machine Learning model to predict house prices.

Initially, the model is trained using historical housing data. After deployment, the housing market changes, and the model starts producing inaccurate predictions.

In this situation, we need to:

1. Collect updated housing data.
2. Validate and preprocess the new data.
3. Retrain the Machine Learning model.
4. Evaluate the updated model.
5. Register the new model version.
6. Deploy the updated model.
7. Monitor its performance again.

This continuous process is called the MLOps Lifecycle.

## Why Do We Need an MLOps Lifecycle?

Without MLOps, managing Machine Learning models in production becomes difficult.

Some common challenges include:

- Managing large datasets.
- Reproducing model training experiments.
- Tracking different model versions.
- Automating model deployment.
- Monitoring model accuracy.
- Detecting data drift.
- Managing infrastructure resources.
- Retraining models when required.

MLOps introduces automation, version control, monitoring, and standard deployment practices to solve these problems.

# 2. Overview of the MLOps Lifecycle

The MLOps Lifecycle contains the following major stages:

1. Data Collection
2. Data Validation and Preparation
3. Feature Engineering
4. Model Development and Training
5. Model Evaluation
6. Experiment Tracking and Model Registry
7. Model Deployment
8. Model Monitoring
9. Model Retraining

These stages are connected and work as a continuous cycle.

# 3. Stage 1 – Data Collection

## What Is Data Collection?

Data Collection is the first stage of the MLOps Lifecycle.

Machine Learning models require data to identify patterns and learn relationships.

The quality and quantity of the collected data can significantly affect the performance of a Machine Learning model.

Data can come from different sources, depending on the business requirement.

## Common Data Sources

### 1. Databases

Data can be collected from relational and NoSQL databases.

Examples:

- MySQL
- PostgreSQL
- MongoDB
- Microsoft SQL Server

Example: A company collects historical customer purchase records from its PostgreSQL database.

### 2. APIs

Applications can collect data from external or internal APIs.

Example:

A weather prediction application collects weather information from a weather API.

### 3. CSV and Excel Files

Datasets can also be available in CSV or Excel formats.

Example:

A company maintains historical house prices in CSV files.

### 4. Application Logs

Application logs can be used to analyze user activity, errors, and system behavior.

Example:

An e-commerce application collects user activity logs to understand customer purchasing behavior.

### 5. Cloud Storage

Large datasets can be stored in cloud object storage.

Examples:

- AWS S3
- Google Cloud Storage
- Azure Blob Storage

## Practical Example – House Price Prediction

Imagine we want to develop a model that predicts house prices.

We collect the following information:

| House Area | Bedrooms | Location | Price |
|---|---:|---|---:|
| 1200 sq ft | 2 | Chennai | ₹50 Lakhs |
| 1500 sq ft | 3 | Chennai | ₹75 Lakhs |
| 1800 sq ft | 3 | Bangalore | ₹90 Lakhs |
| 2000 sq ft | 4 | Hyderabad | ₹110 Lakhs |

This information is called a dataset.

The model uses this historical information to learn the relationship between house characteristics and their prices.

## What Happens in This Stage?

1. Identify the required data.
2. Identify the data sources.
3. Connect to databases, APIs, or storage systems.
4. Extract the required records.
5. Store the collected data in a centralized location.
6. Maintain information about the data source and collection time.

## Common Tools

| Tool | Purpose |
|---|---|
| Python | Collect and process data |
| Pandas | Read CSV and Excel files |
| SQL | Extract database records |
| Apache Kafka | Stream real-time data |
| AWS S3 | Store datasets |
| Google Cloud Storage | Store datasets |
| Apache Airflow | Schedule data workflows |

## Why Is This Stage Important?

A Machine Learning model learns from the data provided to it.

If the collected data is incorrect, incomplete, or outdated, the model may learn incorrect patterns and generate unreliable predictions.

Therefore, data collection is an important foundation of MLOps.

# 4. Stage 2 – Data Validation and Preparation

## What Is Data Validation?

Data Validation is the process of checking whether collected data meets the expected quality requirements before it is used for Machine Learning.

Raw data may contain incorrect information, missing values, duplicate records, or unexpected formats.

If we directly train a model using poor-quality data, its performance may be affected.

## Common Data Problems

### 1. Missing Values

Some records may not contain all required information.

Example:

| Area | Bedrooms | Price |
|---|---:|---:|
| 1200 | 2 | 50 Lakhs |
| 1500 | 3 | Missing |
| 1800 | 3 | 90 Lakhs |

The second record does not contain the house price.

We need to decide whether to remove the record or fill the missing value using an appropriate method.

### 2. Duplicate Records

The same record may appear multiple times.

Example:

| Area | Bedrooms | Price |
|---|---:|---:|
| 1200 | 2 | 50 Lakhs |
| 1200 | 2 | 50 Lakhs |

Duplicate records may affect the training process and should be investigated.

### 3. Incorrect Values

A dataset may contain invalid information.

Example:

| Area | Bedrooms | Price |
|---|---:|---:|
| 1200 | 2 | 50 Lakhs |
| -1500 | 3 | 75 Lakhs |

A negative house area is invalid and requires correction or removal.

### 4. Inconsistent Data Formats

Different systems may store the same information in different formats.

Example:

- Chennai
- chennai
- CHENNAI

These values represent the same location but have different formats.

Data normalization can help standardize them.

## What Is Data Preprocessing?

Data preprocessing is the process of cleaning and transforming raw data into a suitable format for Machine Learning.

Common preprocessing activities include:

1. Handling missing values.
2. Removing duplicate records.
3. Correcting invalid values.
4. Converting data types.
5. Encoding categorical values.
6. Scaling numerical features when necessary.
7. Splitting data into training, validation, and testing datasets.

## What Is Data Splitting?

We generally divide the available dataset into separate portions.

### Training Dataset

Used to train the Machine Learning model.

### Validation Dataset

Used to compare models and tune model parameters during development.

### Testing Dataset

Used for final evaluation using data that was not used for training or model selection.

Example:

Suppose we have 1,000 records.

| Dataset | Percentage | Records |
|---|---:|---:|
| Training | 70% | 700 |
| Validation | 15% | 150 |
| Testing | 15% | 150 |

These percentages are examples. Actual splits depend on the dataset and problem.

## Common Tools

- Python
- Pandas
- NumPy
- Scikit-learn
- Great Expectations
- TensorFlow Data Validation

## Why Is This Stage Important?

Data validation and preprocessing help ensure that the model receives consistent and reliable information.

Better data quality generally leads to better model development and more reliable predictions.

# 5. Stage 3 – Feature Engineering

## What Is Feature Engineering?

Feature Engineering is the process of selecting, creating, or transforming input variables to help a Machine Learning model learn useful patterns.

In Machine Learning, input variables are called features.

The quality of these features can have a significant impact on model performance.

## Example – House Price Prediction

Suppose we have the following raw information:

- House area.
- Number of bedrooms.
- Number of bathrooms.
- Location.
- Construction year.

We can create additional features from the existing information.

For example:

- Age of the house = Current year - Construction year.
- Area per bedroom = House area / Number of bedrooms.
- Total rooms = Bedrooms + Bathrooms.

These newly created variables may provide useful information to the model.

## Common Feature Engineering Activities

### 1. Feature Selection

Selecting the most relevant input variables.

### 2. Feature Creation

Creating new variables from existing information.

### 3. Feature Transformation

Transforming values into a more suitable format.

### 4. Encoding

Converting categorical values into numerical representations.

Example:

Chennai = 0

Bangalore = 1

Hyderabad = 2

In production systems, the same encoding rules must be applied consistently during both training and prediction.

## Common Tools

- Pandas
- NumPy
- Scikit-learn
- Feature Store platforms

## Why Is Feature Engineering Important?

Good features can help a model identify useful relationships in the data.

Poor or irrelevant features can make model training less effective.

# 6. Stage 4 – Model Development and Training

## What Is Model Development?

Model Development is the process of selecting a suitable Machine Learning algorithm and preparing it to solve a particular problem.

Before training a model, we need to understand the business requirement.

For example:

- Predict house prices: Regression.
- Detect spam emails: Classification.
- Group customers: Clustering.

Based on the problem, we select an appropriate algorithm.

## What Is Model Training?

Model Training is the process of providing prepared training data to a Machine Learning algorithm so that it can learn patterns and relationships.

The algorithm adjusts its internal parameters based on the training data.

After training, the algorithm produces a trained model.

## Example – House Price Prediction

Suppose we want to predict house prices based on:

- House area.
- Number of bedrooms.
- Location.

We can use Linear Regression.

The model tries to learn the relationship between the input features and the house price.

For example:

Input:

- Area: 1500 sq ft.
- Bedrooms: 3.
- Location: Chennai.

Output:

- Predicted price: ₹75 Lakhs.

The model learns this relationship from historical examples rather than relying on manually written rules.

## What Are Hyperparameters?

Hyperparameters are settings defined before or during model training that control how the learning process works.

Examples:

- Learning rate.
- Number of training iterations.
- Maximum tree depth.
- Number of trees in a Random Forest.
- Batch size.

Choosing appropriate hyperparameters can improve model performance.

## What Is Hyperparameter Tuning?

Hyperparameter tuning is the process of testing different hyperparameter combinations to identify settings that produce better model performance.

Common approaches include:

- Grid Search.
- Random Search.
- Bayesian Optimization.

## Common Tools

| Tool | Purpose |
|---|---|
| Scikit-learn | Traditional ML training |
| TensorFlow | Deep Learning |
| PyTorch | Deep Learning |
| XGBoost | Gradient boosting |
| MLflow | Experiment tracking |
| Jupyter Notebook | Interactive development |

## What Happens in This Stage?

1. Select an appropriate algorithm.
2. Load the training dataset.
3. Configure model parameters.
4. Train the model.
5. Tune hyperparameters when necessary.
6. Save the trained model.
7. Record training information and metrics.

# 7. Stage 5 – Model Evaluation

## What Is Model Evaluation?

Model Evaluation is the process of checking how well a trained Machine Learning model performs on data that was not used to train it.

Training a model does not guarantee that it will perform correctly on new data.

Therefore, we need to evaluate its performance before deployment.

## Why Do We Need Model Evaluation?

Imagine we train a model to predict house prices.

The model gives accurate predictions for the training dataset but produces incorrect predictions for new houses.

This means the model may not generalize well.

Model evaluation helps identify these issues before production deployment.

## Common Evaluation Metrics

Different Machine Learning problems require different evaluation metrics.

### A. Regression Metrics

Regression is used when the output is a continuous numerical value.

Example:

- House price prediction.
- Temperature prediction.
- Sales forecasting.

**1. Mean Absolute Error (MAE)**

MAE calculates the average absolute difference between actual values and predicted values.

A lower MAE generally indicates better prediction accuracy.

**2. Mean Squared Error (MSE)**

MSE calculates the average of squared prediction errors.

Larger errors receive greater penalties because errors are squared.

**3. Root Mean Squared Error (RMSE)**

RMSE is the square root of MSE.

It measures prediction errors in the same units as the target variable.

**4. R-squared (R²)**

R-squared measures how much of the variation in the target variable is explained by the model.

### B. Classification Metrics

Classification is used when the model predicts categories.

Examples:

- Spam or not spam.
- Fraud or legitimate transaction.
- Approved or rejected.

**1. Accuracy**

The percentage of predictions that are correct.

**2. Precision**

Out of all positive predictions, how many were actually positive?

**3. Recall**

Out of all actual positive cases, how many did the model correctly identify?

**4. F1-score**

The harmonic mean of precision and recall.

It is useful when we need to balance both metrics.

**5. Confusion Matrix**

A table that shows the number of correct and incorrect classification predictions.

## Example

Suppose a house price model produces the following result:

Actual price = ₹75 Lakhs.

Predicted price = ₹73 Lakhs.

Absolute error = ₹2 Lakhs.

We evaluate multiple test records to understand the model's overall performance.

## What Happens If the Model Performs Poorly?

We may need to:

1. Improve data quality.
2. Add relevant features.
3. Select another algorithm.
4. Tune hyperparameters.
5. Collect more training data.
6. Retrain and evaluate the model.

## Common Tools

- Scikit-learn Metrics.
- MLflow.
- TensorBoard.
- Python.

# 8. Stage 6 – Experiment Tracking and Model Registry

This stage is particularly important in production MLOps.

## What Is Experiment Tracking?

During Machine Learning development, we may train multiple models using different algorithms, datasets, and hyperparameters.

Experiment Tracking helps us record and compare these training experiments.

For each experiment, we may record:

- Algorithm used.
- Dataset version.
- Hyperparameters.
- Model accuracy.
- Training duration.
- Model artifacts.
- Source code version.

### Example

Imagine we train three house price prediction models.

| Experiment | Algorithm | MAE |
|---|---|---:|
| Experiment 1 | Linear Regression | 5.2 |
| Experiment 2 | Decision Tree | 4.1 |
| Experiment 3 | Random Forest | 2.8 |

In this example, Random Forest has the lowest MAE among these experiments.

We can use the recorded information to compare the experiments and decide which model to evaluate further.

## What Is MLflow?

MLflow is an open-source platform used to manage the Machine Learning lifecycle.

It provides capabilities such as:

- Experiment tracking.
- Model packaging.
- Model version management.
- Model registry.
- Model deployment integrations.

MLflow helps us track what happened during model training and manage the resulting models.

## What Is a Model Registry?

A Model Registry is a centralized location for managing trained Machine Learning models and their versions.

For example:

- Model v1: Initial model.
- Model v2: Model trained using updated data.
- Model v3: Improved model with different hyperparameters.

A model registry helps teams identify, manage, approve, and promote models through development and production environments.

## Why Do We Need Model Versioning?

- Track model changes.
- Identify the currently deployed model.
- Compare model versions.
- Maintain model history.
- Roll back to an earlier model when necessary.
- Support controlled model releases.

## Common Tools

- MLflow Model Registry.
- Amazon SageMaker Model Registry.
- Google Vertex AI Model Registry.

# 9. Stage 7 – Model Deployment

## What Is Model Deployment?

Model Deployment is the process of making a trained Machine Learning model available for real-world applications.

A trained model may work inside a development environment, but production applications need a reliable way to access it.

We package the model and expose it through an application, API, or batch-processing workflow.

## Different Types of Model Deployment

### 1. REST API Deployment

The model is exposed through an API endpoint.

Applications send input data through an HTTP request and receive predictions.

Example:

An application sends house details to an API and receives the predicted house price.

Common tools:

- FastAPI.
- Flask.

### 2. Docker Deployment

The trained model and its application dependencies are packaged inside a Docker image.

This helps maintain a consistent runtime environment.

Common activities:

1. Create a Python application.
2. Save the trained model.
3. Create a requirements.txt file.
4. Create a Dockerfile.
5. Build the Docker image.
6. Push the image to a container registry.
7. Run the container.

### 3. Kubernetes Deployment

Kubernetes manages containerized model-serving applications.

It provides capabilities such as:

- Container orchestration.
- Scaling.
- Service discovery.
- Load balancing.
- Self-healing.
- Rolling updates.

For larger ML workloads, Kubernetes can also manage GPU-enabled workloads when the infrastructure is configured appropriately.

Common tools:

- Kubernetes.
- KServe.
- Kubeflow.
- Helm.

### 4. Cloud-Based Deployment

Machine Learning models can also be deployed using managed cloud services.

Examples:

- AWS SageMaker.
- Google Vertex AI.
- Azure Machine Learning.

These platforms provide managed capabilities for model hosting, deployment, and monitoring.

## Example – Deploying a House Price Model

Suppose we have a trained house price prediction model.

We can follow this workflow:

1. Save the trained model as an artifact.
2. Create a FastAPI application to load the model.
3. Expose a prediction endpoint.
4. Create a Dockerfile.
5. Build a Docker image.
6. Push the image to a container registry.
7. Deploy the image to Kubernetes.
8. Expose the application through a Kubernetes Service or Ingress.
9. Allow client applications to request predictions.

## Example Architecture

```text
        Client Application
                |
                v
          HTTP Request
                |
                v
          FastAPI Service
                |
                v
        Trained ML Model
                |
                v
         Model Prediction
                |
                v
          HTTP Response
```

# 10. Stage 8 – Model Monitoring

## What Is Model Monitoring?

Model Monitoring is the process of continuously observing a deployed Machine Learning model to ensure that it is operating correctly and producing reliable predictions.

Deployment is not the end of the Machine Learning lifecycle.

After deployment, the model may experience changes in input data, prediction quality, application performance, or infrastructure utilization.

Monitoring helps identify these issues.

## What Should We Monitor?

### 1. Model Performance

Monitor prediction quality using appropriate evaluation metrics when actual results or ground-truth labels become available.

Example:

A house price prediction model initially performs well, but its prediction errors increase over time.

This may indicate that the model needs investigation or retraining.

### 2. Model Latency

Latency is the time taken by the model-serving application to return a prediction.

Example:

A prediction API takes 2 seconds to respond.

We need to monitor whether this response time is acceptable for the application.

### 3. CPU and Memory Utilization

Monitor the infrastructure resources used by the model-serving application.

For example:

- CPU usage.
- Memory usage.
- GPU utilization.
- Storage usage.

Prometheus and Grafana can help monitor these infrastructure metrics.

### 4. Error Rates

Monitor failed requests and application errors.

Examples:

- HTTP 500 errors.
- Model loading failures.
- Prediction failures.
- Request timeouts.

### 5. Data Drift

Data Drift occurs when the statistical distribution of incoming production data changes compared with the data used during model training.

Example:

A house price model was trained using data from Chennai.

Over time, new production requests contain a different distribution of house sizes and locations.

This change may affect model performance.

### 6. Concept Drift

Concept Drift occurs when the relationship between input features and the target variable changes over time.

Example:

Previously, house prices were strongly related to location and area.

Later, market conditions change and other factors become more influential.

The relationship learned by the model may no longer represent current market conditions.

## Common Monitoring Tools

| Tool | Purpose |
|---|---|
| Prometheus | Collect infrastructure and application metrics |
| Grafana | Visualize metrics and dashboards |
| Evidently AI | Analyze data and model quality |
| WhyLabs | ML monitoring and observability |
| Cloud Monitoring | Monitor cloud infrastructure |

## Important Difference

Prometheus and Grafana are useful for infrastructure and application monitoring.

However, they do not automatically tell us whether ML predictions are correct.

For model quality monitoring, we also need model-specific metrics, incoming data analysis, and actual labels when available.

# 11. Stage 9 – Model Retraining

## What Is Model Retraining?

Model Retraining is the process of training an existing Machine Learning model again using new or updated data.

Machine Learning models may become less accurate as real-world conditions change.

Retraining helps the model learn updated patterns.

## Why Is Model Retraining Required?

Consider a house price prediction model trained using historical data from 2024.

By 2026, property prices and market conditions may have changed.

The existing model may no longer produce reliable predictions.

In this situation, we may need to retrain it using updated housing data.

## Model Retraining Workflow

1. Collect new production data.
2. Validate the new data.
3. Preprocess the data.
4. Prepare the updated training dataset.
5. Train a new model.
6. Evaluate the new model.
7. Compare it with the existing production model.
8. Register the new model version.
9. Deploy the new model if it meets the required criteria.
10. Continue monitoring.

## Types of Model Retraining

### 1. Scheduled Retraining

The model is retrained according to a predefined schedule.

Example:

Retrain the model every month.

### 2. Trigger-Based Retraining

Retraining is initiated when a specific condition is met.

Example:

Retrain the model when monitored prediction quality drops below an approved threshold.

### 3. Manual Retraining

An engineer or Data Scientist manually initiates the retraining process.

## Common Tools

- MLflow.
- Kubeflow.
- Apache Airflow.
- Jenkins.
- GitHub Actions.
- Cloud ML platforms.

# 12. Complete MLOps Lifecycle Architecture

The following architecture shows how the stages work together.

```text
                  DATA SOURCES
                       |
                       v
                DATA COLLECTION
                       |
                       v
             DATA VALIDATION
                       |
                       v
              DATA PREPROCESSING
                       |
                       v
              FEATURE ENGINEERING
                       |
                       v
              MODEL DEVELOPMENT
                       |
                       v
                MODEL TRAINING
                       |
                       v
               MODEL EVALUATION
                       |
                       v
            EXPERIMENT TRACKING
                       |
                       v
                MODEL REGISTRY
                       |
                       v
              MODEL DEPLOYMENT
                       |
                       v
               MODEL SERVING
                       |
                       v
               MODEL MONITORING
                       |
                       v
               MODEL RETRAINING
                       |
                       |
                       +---------> MODEL TRAINING
```

The lifecycle is continuous.

Monitoring results, updated data, and changing business requirements can initiate another training and deployment cycle.

# 13. How DevOps Tools Fit into the MLOps Lifecycle

This section connects MLOps with traditional Cloud and DevOps engineering.

### GitHub – Source Code Management

GitHub is used to maintain:

- ML application code.
- Model training scripts.
- Configuration files.
- Dockerfiles.
- CI/CD pipeline definitions.

### Jenkins – CI/CD Automation

Jenkins can automate:

- Code validation.
- Unit testing.
- Data validation.
- Model training workflows.
- Model evaluation.
- Docker image building.
- Image pushing.
- Deployment.

### MLflow – Model Lifecycle Management

MLflow helps manage:

- Training experiments.
- Hyperparameters.
- Model evaluation metrics.
- Model artifacts.
- Model versions.

### Docker – Containerization

Docker packages the model-serving application and its dependencies into a container image.

### Kubernetes – Container Orchestration

Kubernetes helps manage model-serving workloads in production.

It supports:

- Scaling.
- Load balancing.
- Self-healing.
- Rolling updates.
- Resource management.

### Terraform – Infrastructure as Code

Terraform can provision the infrastructure required for ML workloads.

Examples:

- Virtual machines.
- Kubernetes clusters.
- Storage resources.
- Networking.
- Cloud resources.

### Prometheus and Grafana – Monitoring

Prometheus collects infrastructure and application metrics.

Grafana visualizes those metrics through dashboards.

For ML systems, additional model-specific monitoring is needed to understand prediction quality and data changes.

# 14. Real-World MLOps Example

## Use Case: House Price Prediction Application

Imagine an organization wants to develop and deploy an application that predicts house prices.

### Step 1: Collect Data

Collect historical house price information from databases and CSV files.

### Step 2: Prepare Data

Clean missing values, remove duplicates, and transform the data.

### Step 3: Feature Engineering

Select house area, bedrooms, and location as input features.

### Step 4: Train Model

Train a Linear Regression or Random Forest model using Scikit-learn.

### Step 5: Evaluate Model

Calculate MAE, RMSE, and R-squared to understand model performance.

### Step 6: Track and Register Model

Use MLflow to track experiments and register the approved model.

### Step 7: Package Model

Create a FastAPI application and package it with Docker.

### Step 8: Deploy Model

Deploy the Docker image to Kubernetes.

### Step 9: Monitor Model

Monitor API latency, errors, CPU, memory, input data distribution, and prediction quality.

### Step 10: Retrain Model

When new housing data becomes available or model quality degrades, run the retraining pipeline and evaluate the new version.

This is an example of an end-to-end MLOps workflow.

# 15. Difference Between DevOps Lifecycle and MLOps Lifecycle

| Traditional DevOps | MLOps |
|---|---|
| Application development | Model development |
| Source code management | Code, data, and model versioning |
| Application testing | Model evaluation |
| Application build | Model training and packaging |
| Application deployment | Model deployment |
| Application monitoring | Model and infrastructure monitoring |
| Application updates | Model retraining and redeployment |

MLOps extends traditional DevOps practices to support the additional requirements of Machine Learning systems.

# 16. Important MLOps Terminologies

| Term | Meaning |
|---|---|
| Dataset | Collection of data |
| Feature | Input variable used by a model |
| Label | Expected output in supervised learning |
| Training | Teaching an algorithm using data |
| Model | Trained result of an algorithm |
| Hyperparameter | Setting that controls model training |
| Model Registry | Centralized model version management |
| Model Artifact | Saved model or related training output |
| Model Serving | Making a trained model available for predictions |
| Data Drift | Change in incoming data distribution |
| Concept Drift | Change in the relationship between inputs and target |
| Retraining | Training a model again using updated data |

# 17. Key Takeaways

- MLOps manages the complete Machine Learning lifecycle.
- Data collection is the starting point.
- Data validation and preprocessing improve data quality.
- Feature engineering helps create useful model inputs.
- Model training enables algorithms to learn patterns.
- Model evaluation measures model performance.
- Experiment tracking helps compare training runs.
- Model Registry manages model versions.
- Docker packages model-serving applications.
- Kubernetes manages containerized ML workloads.
- Model monitoring helps identify infrastructure and ML performance issues.
- Model retraining helps models adapt to changing real-world data.
- DevOps automation is an important part of production MLOps.
