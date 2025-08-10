#!/usr/bin/env python3
"""
Test script for Plant Disease Detection API
"""

import requests
import json
import time
import sys
from pathlib import Path

def test_api_health():
    """Test if the API is running"""
    try:
        response = requests.get("http://localhost:8000/docs", timeout=5)
        if response.status_code == 200:
            print("SUCCESS: API is running and accessible")
            return True
        else:
            print(f"ERROR: API returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("ERROR: Could not connect to API. Make sure the service is running.")
        return False
    except Exception as e:
        print(f"ERROR: Error testing API: {e}")
        return False

def test_prediction_endpoint(plant_type, image_path):
    """Test the prediction endpoint with a sample image"""
    if not Path(image_path).exists():
        print(f"ERROR: Image file not found: {image_path}")
        return False
    
    try:
        with open(image_path, 'rb') as f:
            files = {'file': f}
            data = {'plant_type': plant_type}
            
            response = requests.post(
                "http://localhost:8000/predict",
                files=files,
                data=data,
                timeout=30
            )
        
        if response.status_code == 200:
            result = response.json()
            print(f"SUCCESS: Prediction successful for {plant_type}")
            print(f"   Predicted disease: {result.get('predicted_disease')}")
            print(f"   Confidence: {result.get('confidence')}%")
            print(f"   Status: {result.get('status')}")
            return True
        else:
            print(f"ERROR: Prediction failed with status code: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"ERROR: Error during prediction: {e}")
        return False

def main():
    print("Testing Plant Disease Detection API")
    print("=" * 50)
    
    # Test API health
    if not test_api_health():
        sys.exit(1)
    
    print("\nTesting prediction endpoints...")
    
    # Test with different plant types (you'll need to provide actual image files)
    test_cases = [
        ("tomato", "test_images/tomato_sample.jpg"),
        ("apple", "test_images/apple_sample.jpg"),
        ("corn", "test_images/corn_sample.jpg")
    ]
    
    successful_tests = 0
    total_tests = len(test_cases)
    
    for plant_type, image_path in test_cases:
        print(f"\nTesting {plant_type} prediction...")
        if test_prediction_endpoint(plant_type, image_path):
            successful_tests += 1
        time.sleep(1)  # Small delay between requests
    
    print("\n" + "=" * 50)
    print(f"Test Results: {successful_tests}/{total_tests} tests passed")
    
    if successful_tests == total_tests:
        print("SUCCESS: All tests passed! API is working correctly.")
    else:
        print("WARNING: Some tests failed. Check the API logs for more details.")
        sys.exit(1)

if __name__ == "__main__":
    main()
