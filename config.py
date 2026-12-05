import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class AgentConfig:
    api_key: str = os.getenv("GEMINI_API_KEY", "")
    reasoning_model: str = "gemini-2.5-flash"
    image_model: str = "imagen-3.0-generate-002"
    output_dir: str = os.getenv("OUTPUT_DIR", "outputs")
    aspect_ratio: str = "16:9"  # Standard desktop wallpaper aspect ratio

    def validate(self) -> None:
        api_key = self.api_key.strip()
        if not api_key or api_key.lower() == "your_gemini_api_key_here":
            raise ValueError(
                "GEMINI_API_KEY is missing or still set to the example placeholder. "
                "Add a valid Gemini API key to your .env file or environment."
            )
        os.makedirs(self.output_dir, exist_ok=True)
