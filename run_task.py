import argparse
import json
import os
import sys

from src.models import ThemeSongRequest
from src.pipeline import run_pipeline

def main():
    parser = argparse.ArgumentParser(description="Boock 20-Second Theme Song Generator CLI")
    parser.add_argument("--input", type=str, help="Path to input JSON file")
    parser.add_argument("--input-dir", type=str, help="Directory containing multiple input JSON files")
    
    args = parser.parse_args()
    
    if not args.input and not args.input_dir:
        print("Error: Must provide either --input or --input-dir")
        sys.exit(1)
        
    tasks = []
    if args.input:
        tasks.append(args.input)
    if args.input_dir:
        for f in os.listdir(args.input_dir):
            if f.endswith(".json"):
                tasks.append(os.path.join(args.input_dir, f))
                
    results = []
    
    for task_file in tasks:
        print(f"Processing task from: {task_file}")
        with open(task_file, "r") as f:
            data = json.load(f)
            
        request = ThemeSongRequest(**data)
        response = run_pipeline(request)
        
        results.append(response.model_dump())
        
        print("Output Result:")
        print(json.dumps(response.model_dump(), indent=2))
        
    # If any task failed, exit with 1
    if any(r["status"] == "failed" for r in results):
        sys.exit(1)
        
if __name__ == "__main__":
    main()
