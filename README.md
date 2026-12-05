# 🏄‍♂️🐱 California Surfing Cat — Multimodal AI Agent

A Python-based multimodal AI agent that transforms simple creative prompts into cinema-grade desktop wallpapers featuring a surfing cat against an iconic California beach backdrop.

---

## 🏗️ Architecture & Design

This project implements a two-stage multimodal pipeline:

1. **Prompt & Scene Architect (Text LLM):** Uses `gemini-2.5-flash` to expand a brief user concept into detailed photographic, lighting, and artistic specifications (e.g., golden hour Malibu lighting, dynamic water spray, surf photography lens).
2. **Visual Synthesis Engine (Image Generation Model):** Uses the Google GenAI SDK (`google-genai`) with `imagen-3.0-generate-002` to synthesize the final 16:9 desktop wallpaper and save it locally.

---

## 📁 Project Structure

```text
cat-surfing-agent/
├── .env.example          # Environment variable template
├── requirements.txt      # Project dependencies
├── config.py             # Configuration & model settings
├── agent.py              # Core AI Agent logic (Prompt refinement + Image generation)
├── main.py               # CLI entry point
└── README.md             # Project documentation
```

---

## 🚀 Setup & Installation

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure your API key
Copy the example environment file and add your Gemini API key:
```bash
cp .env.example .env
```
Open `.env` and set your key:
```env
GEMINI_API_KEY=your_gemini_api_key_here
OUTPUT_DIR=outputs
```

---

## 💻 Usage

### Run with the default California beach theme
```bash
python main.py
```

### Run with custom beach, cat, and style flags
```bash
python main.py \
  --concept "A fluffy Maine Coon cat riding a longboard wave" \
  --vibe "Venice Beach California palm trees, pastel vaporwave sunset sky, retro 35mm film grain wallpaper" \
  --aspect-ratio "16:9"
```

### CLI Options
| Flag | Description | Default |
| :--- | :--- | :--- |
| `--concept` | Core description of the cat and surfing action | Orange tabby cat with sunglasses on a retro surfboard |
| `--vibe` | Lighting, beach location, and artistic style | Santa Monica / Malibu golden hour sunset, 8k wallpaper |
| `--aspect-ratio` | Output image aspect ratio (`16:9`, `4:3`, `1:1`, `9:16`) | `16:9` |
