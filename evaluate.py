import requests
import time

# The questions we want to test
test_cases = [
    {"type": "Vector", "q": "Find me a company that works with sustainable energy."},
    {"type": "Graph",  "q": "Who is the CEO of FinSecure?"},
    {"type": "Mixed",  "q": "Find a company that does Healthcare and tell me its revenue."}
]

print("--- STARTING EVALUATION ---")

for test in test_cases:
    question = test["q"]
    q_type = test["type"]
    
    print(f"\n[Test Type: {q_type}] Question: {question}")
    
    # Start Timer
    start_time = time.time()
    
    try:
        response = requests.post("http://127.0.0.1:8000/ask", json={"question": question})
        end_time = time.time()
        
        duration = round(end_time - start_time, 2)
        answer = response.json().get("answer")
        
        print(f"⏱️ Time Taken: {duration} seconds")
        print(f"🤖 Answer: {answer}")
        print("✅ Status: Success")
        
    except Exception as e:
        print(f"❌ Status: Failed ({e})")

print("\n--- EVALUATION COMPLETE ---")
