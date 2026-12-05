# cat-surfing-with-AWS------Multi-model-



# 🏄‍♂️🐱 California Surfing Cat — Multimodal AI Agent

A Python-based multimodal AI agent that transforms simple creative prompts into cinema-grade desktop wallpapers featuring a surfing cat against an iconic California beach backdrop.


<img width="2880" height="1800" alt="image" src="https://github.com/user-attachments/assets/e19a71f8-cfe8-4792-8238-365482687feb" />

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
└── main.py               # CLI entry point

cat-surfing-agent/
├── .env.example          # Environment variable template
├── requirements.txt      # Project dependencies
├── config.py             # Configuration & model settings
├── agent.py              # Core AI Agent logic (Prompt refinement + Image generation)
└── main.py               # CLI entry point


<img width="2880" height="1800" alt="image" src="https://github.com/user-attachments/assets/04940d72-fa1f-4645-b02f-d2ca974583f8" />


Architecture & Design
This project implements a multimodal AI agent in Python capable of interpreting creative prompts, refining scene specifications via an LLM, and generating high-resolution visual assets (specifically a cat surfing against a California beach wallpaper backdrop).

The architecture follows a two-stage pipeline:

Prompt & Scene Architect (Text LLM): Expands the user's brief concept into detailed photographic, lighting, and artistic specifications (e.g., golden hour Malibu lighting, dynamic water spray, surf photography lens).

Visual Synthesis Engine (Image Generation Model): Uses the Google GenAI SDK (google-genai) with imagen-3.0-generate-002 to synthesize the final 16:9 wallpaper and save it locally.


python main.py \
  --concept "A fluffy Maine Coon cat riding a longboard wave" \
  --vibe "Venice Beach California palm trees, pastel vaporwave sunset sky, retro 35mm film grain wallpaper"
  python main.py

  cp .env.example .env
# Edit .env and insert your GEMINI_API_KEY

pip install -r requirements.txt

1. Setup & Dependencies
requirements.txt

google-genai>=1.0.0
python-dotenv>=1.0.0
pillow>=10.0.0

.env.example
Rename this file to .env and add your Gemini API key:

GEMINI_API_KEY=your_gemini_api_key_here
OUTPUT_DIR=outputs


import argparse
from config import AgentConfig
from agent import SurfingCatWallpaperAgent


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="AI Agent for generating California Surfing Cat desktop wallpapers."
    )
    parser.add_argument(
        "--concept",
        type=str,
        default="An orange tabby cat wearing tiny sunglasses balancing skillfully on a retro striped surfboard riding a curling blue wave in California",
        help="Core description of the cat and surfing action.",
    )
    parser.add_argument(
        "--vibe",
        type=str,
        default="Santa Monica / Malibu golden hour sunset, palm trees and coastal cliffs in the background, crisp water droplets, 8k desktop wallpaper",
        help="Artistic style, lighting, and California beach details.",
    )
    parser.add_argument(
        "--aspect-ratio",
        type=str,
        default="16:9",
        choices=["16:9", "4:3", "1:1", "9:16"],
        help="Wallpaper aspect ratio (default: 16:9).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    config = AgentConfig(aspect_ratio=args.aspect_ratio)
    agent = SurfingCatWallpaperAgent(config=config)

    try:
        saved_file = agent.generate_wallpaper(
            concept=args.concept,
            vibe=args.vibe,
        )
        print(f"\nReady to set as desktop background: {saved_file}")
    except Exception as e:
        print(f"\n[Error] Agent execution failed: {e}")


if __name__ == "__main__":
    main()

    import os
import time
from io import BytesIO
from PIL import Image
from google import genai
from google.genai import types
from config import AgentConfig


class SurfingCatWallpaperAgent:
    """
    AI Agent that plans, enhances, and generates high-resolution desktop wallpapers
    featuring a surfing cat with a California beach backdrop.
    """

    def __init__(self, config: AgentConfig):
        self.config = config
        self.config.validate()
        self.client = genai.Client(api_key=self.config.api_key)

    def _plan_scene_prompt(self, user_concept: str, vibe: str) -> str:
        """
        Uses Gemini to transform a basic idea into a rich, cinema-grade
        image generation prompt tailored for California surf photography.
        """
        system_instruction = (
            "You are an expert commercial surf photographer and AI art director. "
            "Your job is to expand a simple scene request into a vivid, highly detailed "
            "image generation prompt. Focus on lighting, camera lens, water physics, "
            "fur texture, surfboard details, and iconic California coastal scenery "
            "(e.g., palm trees, golden cliffs, Pacific waves, sunset/golden hour). "
            "Output ONLY the final image prompt with no conversational filler."
        )

        prompt_request = (
            f"Base Concept: {user_concept}\n"
            f"Requested Vibe/Style: {vibe}\n"
            "Requirements: Desktop wallpaper composition, rule of thirds, "
            "ultra-detailed, sharp focus on the cat, dynamic ocean spray."
        )

        response = self.client.models.generate_content(
            model=self.config.reasoning_model,
            contents=prompt_request,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.7,
            ),
        )
        return response.text.strip()

    def generate_wallpaper(
        self,
        concept: str = "A cool cat surfing a big ocean wave on a California beach",
        vibe: str = "Golden hour Malibu sunset, vibrant colors, photorealistic action shot",
        filename_prefix: str = "california_surfing_cat",
    ) -> str:
        """
        Executes the full agent workflow:
        1. Refines the prompt using reasoning model.
        2. Generates the 16:9 image using Imagen 3.
        3. Saves and returns the path to the generated wallpaper.
        """
        print(f"[Agent] Planning visual composition for: '{concept}'...")
        enriched_prompt = self._plan_scene_prompt(concept, vibe)
        print(f"[Agent] Enriched Prompt:\n  -> {enriched_prompt}\n")

        print(f"[Agent] Synthesizing {self.config.aspect_ratio} wallpaper via {self.config.image_model}...")
        result = self.client.models.generate_images(
            model=self.config.image_model,
            prompt=enriched_prompt,
            config=types.GenerateImagesConfig(
                number_of_images=1,
                output_mime_type="image/png",
                aspect_ratio=self.config.aspect_ratio,
                person_generation="DONT_ALLOW",
            ),
        )

        if not result.generated_images:
            raise RuntimeError("Image generation returned no results.")

        # Extract image bytes and save via Pillow
        generated_image = result.generated_images[0]
        image = Image.open(BytesIO(generated_image.image.image_bytes))

        timestamp = int(time.time())
        output_path = os.path.join(
            self.config.output_dir, f"{filename_prefix}_{timestamp}.png"
        )
        image.save(output_path, format="PNG")

        print(f"[Agent] Success! Wallpaper saved to: {output_path}")
        return output_path



        import os
import time
from io import BytesIO
from PIL import Image
from google import genai
from google.genai import types
from config import AgentConfig


class SurfingCatWallpaperAgent:
    """
    AI Agent that plans, enhances, and generates high-resolution desktop wallpapers
    featuring a surfing cat with a California beach backdrop.
    """

    def __init__(self, config: AgentConfig):
        self.config = config
        self.config.validate()
        self.client = genai.Client(api_key=self.config.api_key)

    def _plan_scene_prompt(self, user_concept: str, vibe: str) -> str:
        """
        Uses Gemini to transform a basic idea into a rich, cinema-grade
        image generation prompt tailored for California surf photography.
        """
        system_instruction = (
            "You are an expert commercial surf photographer and AI art director. "
            "Your job is to expand a simple scene request into a vivid, highly detailed "
            "image generation prompt. Focus on lighting, camera lens, water physics, "
            "fur texture, surfboard details, and iconic California coastal scenery "
            "(e.g., palm trees, golden cliffs, Pacific waves, sunset/golden hour). "
            "Output ONLY the final image prompt with no conversational filler."
        )

        prompt_request = (
            f"Base Concept: {user_concept}\n"
            f"Requested Vibe/Style: {vibe}\n"
            "Requirements: Desktop wallpaper composition, rule of thirds, "
            "ultra-detailed, sharp focus on the cat, dynamic ocean spray."
        )

        response = self.client.models.generate_content(
            model=self.config.reasoning_model,
            contents=prompt_request,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.7,
            ),
        )
        return response.text.strip()

    def generate_wallpaper(
        self,
        concept: str = "A cool cat surfing a big ocean wave on a California beach",
        vibe: str = "Golden hour Malibu sunset, vibrant colors, photorealistic action shot",
        filename_prefix: str = "california_surfing_cat",
    ) -> str:
        """
        Executes the full agent workflow:
        1. Refines the prompt using reasoning model.
        2. Generates the 16:9 image using Imagen 3.
        3. Saves and returns the path to the generated wallpaper.
        """
        print(f"[Agent] Planning visual composition for: '{concept}'...")
        enriched_prompt = self._plan_scene_prompt(concept, vibe)
        print(f"[Agent] Enriched Prompt:\n  -> {enriched_prompt}\n")

        print(f"[Agent] Synthesizing {self.config.aspect_ratio} wallpaper via {self.config.image_model}...")
        result = self.client.models.generate_images(
            model=self.config.image_model,
            prompt=enriched_prompt,
            config=types.GenerateImagesConfig(
                number_of_images=1,
                output_mime_type="image/png",
                aspect_ratio=self.config.aspect_ratio,
                person_generation="DONT_ALLOW",
            ),
        )

        if not result.generated_images:
            raise RuntimeError("Image generation returned no results.")

        # Extract image bytes and save via Pillow
        generated_image = result.generated_images[0]
        image = Image.open(BytesIO(generated_image.image.image_bytes))

        timestamp = int(time.time())
        output_path = os.path.join(
            self.config.output_dir, f"{filename_prefix}_{timestamp}.png"
        )
        image.save(output_path, format="PNG")

        print(f"[Agent] Success! Wallpaper saved to: {output_path}")
        return output_path

        
