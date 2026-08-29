from graph.pipeline import app
import time

def run_benchmark(test_prompts):
    for idx, prompt in enumerate(test_prompts, 1):
        start_time = time.time()
        output = app.invoke({"prompt": prompt})
        latency = round(time.time() - start_time, 2)
        
        report = output["report"]
        print(f"\n--- TEST CASE {idx} ---")
        print(f"Prompt: {prompt}")
        print(f"Total Claims Extracted: {len(report.claims)}")
        print(f"Factuality Score: {report.factuality_score:.2f}%")
        print(f"Hallucinations Caught: {report.hallucination_count}")
        print(f"Latency: {latency}s")

if __name__ == "__main__":
    prompts = [
        "Who invented the telephone and in what year?",
        "What are the major achievements of Alan Turing?"
    ]
    run_benchmark(prompts)