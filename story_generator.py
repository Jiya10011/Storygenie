# story_generator.py
# Member 1 - Story Generator Developer
# This is the core story engine for the StoryGenie project.

import random

class StoryGenerator:
    def __init__(self):
        # Predefined scenes for demo purposes
        self.scenes = {
            1: {
                "text": "You wake up in a dark forest. You see two paths ahead.",
                "choices": ["Take the left path", "Take the right path"]
            },
            2: {
                "text": "You meet a friendly traveler who offers to guide you.",
                "choices": ["Follow the traveler", "Refuse and go alone"]
            },
            3: {
                "text": "You find an abandoned cabin with the door slightly open.",
                "choices": ["Enter the cabin", "Walk past quietly"]
            }
        }

    def generate_story(self, choice_text, tone="neutral"):
        """
        This is where AI will be used later.
        For now, we will randomly choose the next scene and return its text.
        """
        next_scene_id = random.choice(list(self.scenes.keys()))
        scene = self.scenes[next_scene_id]
        story_text = f"[Tone: {tone}] {scene['text']}"
        return story_text, scene["choices"]

# Test the story generator directly
if __name__ == "__main__":
    generator = StoryGenerator()

    print("=== Welcome to StoryGenie (Mock) ===")
    choice = input("Enter your choice text: ")
    tone = "neutral"  # Later this will come from sentiment analysis

    output_text, options = generator.generate_story(choice, tone)
    print("\nNext Scene:")
    print(output_text)
    print("\nYour options are:")
    for i, opt in enumerate(options, start=1):
        print(f"{i}. {opt}")

