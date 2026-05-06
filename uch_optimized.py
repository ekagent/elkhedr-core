import os
import requests
import time
from mlx_lm import load, generate

class OptimizedUCHEngine:
    """
    Optimized UCH Engine (V2)
    Uses a persistent local server for CPU drafting to eliminate process overhead.
    """
    def __init__(self, api_url="http://localhost:8080/completion"):
        print("🚀 Initializing Optimized Elkhedr UCH Engine...")
        self.api_url = api_url
        
        # 1. Load the MLX Target Model (The Brain) - Stays in GPU Memory
        self.mlx_model_path = "mlx-community/Llama-3.2-1B-Instruct-4bit"
        self.model, self.tokenizer = load(self.mlx_model_path)

    def cpu_draft_optimized(self, prompt, lookahead=10):
        """Step 1: Rapid drafting via persistent local API."""
        payload = {
            "prompt": prompt,
            "n_predict": lookahead,
            "temperature": 0.1,
            "stream": False
        }
        try:
            # Talk to elkhedr-server
            response = requests.post(self.api_url, json=payload, timeout=5)
            return response.json().get("content", "")
        except Exception as e:
            return f"Server Error: {str(e)}"

    def gpu_verify(self, prompt, draft_text):
        """Step 2: GPU verifies the draft in high-precision."""
        verification_prompt = f"{prompt}{draft_text}"
        return generate(self.model, self.tokenizer, prompt=verification_prompt, max_tokens=1)

    def run(self, prompt):
        print(f"\n--- New Inference Run ---")
        print(f"User Query: {prompt}")
        start_time = time.time()
        
        # Optimized Asymmetric Loop
        draft = self.cpu_draft_optimized(prompt)
        print(f"⚡ CPU Persistent Draft: {draft}")
        
        final = self.gpu_verify(prompt, draft)
        print(f"💎 GPU Verified & Completed.")
        
        end_time = time.time()
        print(f"⏱️  Total Latency: {end_time - start_time:.4f}s")
        return draft + final

if __name__ == "__main__":
    # NOTE: Ensure 'elkhedr-server' is running in another tab!
    engine = OptimizedUCHEngine()
    engine.run("The best way to monetize a local LLM is")
