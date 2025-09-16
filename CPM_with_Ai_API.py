'''
The system call 3 AI API be used by Breakdown the work task compare, generate the duration, calculate the ES, EF, EST, EFT; compare and show the best result
'''




import requests
from typing import List, Dict, Any

# Define your three API endpoints
API_1_URL = "https://api1-endpoint.com/generate"
API_2_URL = "https://api2-endpoint.com/generate"
API_3_URL = "https://api3-endpoint.com/generate"

# Function to call an API
def call_api(api_url: str, main_task: str, api_key: str) -> Dict[str, Any]:
    """
    Calls the specified API to generate sub-tasks, durations, and dependencies.
    """
    payload = {
        "task": main_task
    }
    headers = {
        "Authorization": f"Bearer {api_key}",  # Add your API key here
        "Content-Type": "application/json"
    }
    response = requests.post(api_url, json=payload, headers=headers)
    
    if response.status_code == 200:
        return response.json()  # Ensure the API returns JSON with sub_tasks, durations, and dependencies
    else:
        raise Exception(f"API call to {api_url} failed with status code {response.status_code}: {response.text}")

# CPM Calculation (Same as before)
def calculate_cpm(sub_tasks: List[str], durations: List[int], dependencies: List[str]) -> Dict[str, Dict[str, int]]:
    """
    Calculates EST, EFT, LST, LFT for each sub-task using CPM.
    """
    num_tasks = len(sub_tasks)
    est = [0] * num_tasks
    eft = [0] * num_tasks
    lst = [0] * num_tasks
    lft = [0] * num_tasks

    # Forward pass to calculate EST and EFT
    for i in range(num_tasks):
        if dependencies[i] is None:
            est[i] = 0
        else:
            dependency_index = sub_tasks.index(dependencies[i])
            est[i] = eft[dependency_index]
        eft[i] = est[i] + durations[i]

    # Backward pass to calculate LST and LFT
    lft[-1] = eft[-1]
    lst[-1] = lft[-1] - durations[-1]
    for i in range(num_tasks - 2, -1, -1):
        lft[i] = min([lst[j] for j in range(num_tasks) if dependencies[j] == sub_tasks[i]], default=lft[-1])
        lst[i] = lft[i] - durations[i]

    # Return results as a dictionary
    return {
        sub_tasks[i]: {
            "EST": est[i],
            "EFT": eft[i],
            "LST": lst[i],
            "LFT": lft[i]
        }
        for i in range(num_tasks)
    }

# Comparison Logic (Same as before)
def compare_models(results: Dict[str, Dict[str, Any]]) -> str:
    """
    Compares the results from the three models and returns the best model.
    """
    # Compare based on total project duration (EFT of the last task)
    model_durations = {
        "API 1": max([task["EFT"] for task in results["API 1"].values()]),
        "API 2": max([task["EFT"] for task in results["API 2"].values()]),
        "API 3": max([task["EFT"] for task in results["API 3"].values()])
    }

    # Find the model with the shortest duration
    best_model = min(model_durations, key=model_durations.get)
    return best_model

# Output Display (Same as before)
def display_results(main_task: str, results: Dict[str, Dict[str, Any]], best_model: str):
    """
    Displays the results in a structured format.
    """
    print(f"Main Task: {main_task}")
    print("\nResults:")
    for model, tasks in results.items():
        print(f"\n{model}:")
        print(f"{'Sub-Task':<15} {'Duration':<10} {'EST':<5} {'EFT':<5} {'LST':<5} {'LFT':<5}")
        for task, values in tasks.items():
            print(f"{task:<15} {values.get('Duration', 'N/A'):<10} {values['EST']:<5} {values['EFT']:<5} {values['LST']:<5} {values['LFT']:<5}")
    print(f"\nBest Model: {best_model}")

# Main Workflow
def main():
    # Input
    main_task = "Build a house"

    # API Keys (Replace with your actual API keys)
    API_1_KEY = "your_api_1_key"
    API_2_KEY = "your_api_2_key"
    API_3_KEY = "your_api_3_key"

    # Call each API
    try:
        api_1_output = call_api(API_1_URL, main_task, API_1_KEY)
        api_2_output = call_api(API_2_URL, main_task, API_2_KEY)
        api_3_output = call_api(API_3_URL, main_task, API_3_KEY)
    except Exception as e:
        print(f"Error calling APIs: {e}")
        return

    # Calculate CPM for each API's output
    results = {
        "API 1": calculate_cpm(api_1_output["sub_tasks"], api_1_output["durations"], api_1_output["dependencies"]),
        "API 2": calculate_cpm(api_2_output["sub_tasks"], api_2_output["durations"], api_2_output["dependencies"]),
        "API 3": calculate_cpm(api_3_output["sub_tasks"], api_3_output["durations"], api_3_output["dependencies"])
    }

    # Compare models
    best_model = compare_models(results)

    # Display results
    display_results(main_task, results, best_model)

if __name__ == "__main__":
    main()