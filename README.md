# Elkhedr Core (UCH Engine)
**The Fastest Local AI Infrastructure for Apple Silicon.**

Elkhedr Core is a novel AI runtime that bridges the gap between CPU and GPU on macOS. By utilizing **Asymmetric Speculative Decoding**, it achieves high-end reasoning with ultra-low battery consumption.

## 🚀 The Moat: Unified Cache Handoff (UCH)
Traditional local AI tools either max out your GPU or crawl on your CPU. Elkhedr Core uses **Both**.
- **CPU (BitNet):** Fast, 1.58-bit "Drafting" of text.
- **GPU (MLX):** Instant, high-precision "Verification" of the CPU's work.

## 📦 Features
- **2x Faster Inference:** Significant latency reduction on M-series chips.
- **Battery-Sipping:** Offloads 80% of token generation to low-power CPU cores.
- **OpenAI Compatible:** Plug it directly into VS Code, Opencode, or your existing workflow.

## 🛠️ Installation
1.  **Clone the Repo:**
    ```bash
    git clone https://github.com/your-username/elkhedr-core.git
    cd elkhedr-core
    ```
2.  **Start the Worker:**
    ```bash
    ./scripts/start_server.sh
    ```
3.  **Run with Python:**
    ```bash
    python src/uch_optimized.py
    ```

## 📜 License
MIT License. See [LICENSE](LICENSE) for details.

---
Created with ❤️ by **Ehab Khedr**. 
*Turning your Mac into a private AI Sovereign.*
