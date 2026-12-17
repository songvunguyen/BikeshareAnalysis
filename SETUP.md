# Project Set Up Guide (Local)

0. Prerequisites
   - Install Python 3.14 with pip
   - Install git

1. Clone the Repository

    Open the terminal and enter command
    ```bash 
    git clone https://github.com/songvunguyen/BikeshareAnalysis.git 
    ```

    Navigate to the project directory:
    ```bash 
    cd BikeshareAnalysis
    ```
2. Create a Python Virtual Enviroment
    
    ```bash 
    python3 -m venv .venv
    ```
    Activate Python enviroment
    ```bash 
    source .venv/bin/activate
    ```

3. Install the requirement Python packages
    
    ```bash 
    pip install -r requirements.txt
    ```

4. Data Prep and Cleaning
    
    ```bash 
    python3 main.py
    ```

5. Run each machine learning models

    Linear Regression:
    ```bash 
    python3 models/LR.py
    ```
    Poisson Regression:
    ```bash 
    python3 models/PR.py
    ```
    Random Forest Regression:
    ```bash 
    python3 models/RF.py
    ```
    Results should be output to the terminal