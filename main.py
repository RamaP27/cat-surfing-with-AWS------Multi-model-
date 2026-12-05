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

    try:
        config = AgentConfig(aspect_ratio=args.aspect_ratio)
        agent = SurfingCatWallpaperAgent(config=config)
        saved_file = agent.generate_wallpaper(
            concept=args.concept,
            vibe=args.vibe,
        )
        print(f"\nReady to set as desktop background: {saved_file}")
    except Exception as e:
        print(f"\n[Error] Agent execution failed: {e}")


if __name__ == "__main__":
    main()
