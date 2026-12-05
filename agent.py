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
