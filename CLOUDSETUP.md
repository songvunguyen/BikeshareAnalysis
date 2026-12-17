# Project Set Up Guide (Cloud)

0. Prerequisites
   - Access to the Nautilus Kubernetes cluster
   - Acesss to the gp-engine-mizzou-dsa-cloud namespace
   - Set gp-engine-mizzou-dsa-cloud as default namespace using kubectl config so you don't have to type it everytime

1. Clone the Repository

    Open the Nautilus terminal and enter command
    ```bash 
    git clone https://github.com/songvunguyen/BikeshareAnalysis.git 
    ```

    Navigate to the project directory:
    ```bash 
    cd BikeshareAnalysis
    ```
2. Apply Machine Learning jobs, where it will pull Docker Image from gitlab and run ML Python scripts
    
    Linear Regression:
    ```bash 
    kubectl apply -f linear-regression-job.yaml
    ```
    Poisson Regression:
    ```bash 
    kubectl apply -f poisson-regression-job.yaml
    ```
    Random Forest Regression:
    ```bash 
    kubectl apply -f random-forest-job.yaml
    ```
3. Verify Pods and Jobs status
   ```bash 
    kubectl get pods
   ```
   ```bash 
    kubectl get jobs
   ```
   Wait until everything have the status COMPLETE

4. View result through pod logs
   ```bash 
    kubectl logs <sknxt5-pod-name>
   ```
5. View saved best models on persistent storage
   Create a temporary pod to view persistent storage
   ```bash
    kubectl apply -f pod_pvc.yml
   ```
   Check pod status
   ```bash
    kubectl get pods
   ```

   When it is RUNNING, enter the pod's terminal
   ```bash
    kubectl exec -it <sknxt5-pod-name> -- bash
   ```
   Navigate to the mounted directory and listed the files to see saved models, exit when done:
   ```bash
    cd /data
    ls -la
    exit
   ```
6. Clean up resources
   Delete temporary persistent storage pod
   ```bash
    kubectl delete -f pod_pvc.yml
   ```
   Delete machine learning jobs, which should also delete associate pods
   ```bash
    kubectl delete -f linear-regression-job.yaml
    kubectl delete -f poisson-regression-job.yaml
    kubectl delete -f random-forest-job.yaml
   ```

   Check to make sure everything clean up
   ```bash
    kubectl get pods
    kubectl get jobs
   ```