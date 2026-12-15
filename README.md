# Seoul Bike Sharing Demand Analysis 
## By Song Vu Nguyen

### Project Overview
I will use my final project in DATA_SCI 7020 class, using the Seoul Bike Sharing Demand dataset from the UCI Machine Learning Repository. I will do data cleaning and format it appropriately for machine learning. For the cloud, I will use Kubernetes Job for machine learning tasks. I will request 1 CPU, and 4GB of memory and mount the persistent volume that I created in class to store the best models.

Modern cities with a large population come with a large number of cars, causing daily traffic jams and pollution that harms the environment. Recently, companies have provided bike-sharing services in big cities as a solution. However, there is a limited number of bikes, so forecasting demand throughout the day would help provide the optimal number of bikes. My goal is to utilize different factors that affect the number of bikes rented and make predictions to meet people's demand.

For machine learning, I plan to build models using different algorithms such as Random Forest, Linear Regression, and Poisson Regression. All code will be implemented as standalone Python scripts, package my environment in a Docker image and automatically publish it using the GitLab CI pipeline. I will submit training workflows as batch Kubernetes Jobs using YAML manifests. Finally, the results of my best model will be stored as log files on the mounted PVC. Models success will be measured through metrics such as Mean Squared Error and R2 value.

Through this project, I hope to build an ML model that can predict bike-sharing demand as accurately as possible. However, with limited cloud resources, I anticipate limiting the number of parameter-tweaking jobs my model can run to reach optimal solutions.

### Project Structure

```text
BikeshareAnalysis/
│
├── data/
│   ├── CleanedBikeData.csv              # Cleaned data
│   └── SeoulBikeData.csv                # Raw data
│
├── models/
│   ├── LR.py                            # Linear regression Python script
│   ├── PR.py                            # Poisson regression Python script
│   └── RF.py                            # Random Forest regression Python script
│
├── screenshots/                         # Screenshots proof of execution
│   ├── NguyenS_JobCreation.png
│   ├── NguyenS_LinearRegressionLogs.png
│   ├── NguyenS_PersistentStorage.png
│   ├── NguyenS_PoissonRegressionLogs1...
│   ├── NguyenS_PoissonRegressionLogs2...
│   └── NguyenS_RandomForestRegression...
│
├── .dockerignore
├── .gitignore
├── .gitlab-ci.yml
├── AI_Disclosure_Form.docx
├── CLOUDSETUP.md
├── Dockerfile
├── linear-regression-job.yaml
├── main.py                              # Main Python script to clean data
├── pod_pvc.yml
├── poisson-regression-job.yaml
├── random-forest-job.yaml
├── README.md
├── requirements.txt
└── SETUP.md
```

## Run Instruction
[Setup Instructions on SETUP.md](SETUP.md)

## Cloud Run Instruction
[Cloud Setup Instructions on CLOUDSETUP.md](CLOUDSETUP.md)

