import json
import requests
import os

class FashionPromptArchitect:
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(s):
        # Load models from config if possible, otherwise use defaults
        config_path = os.path.join(os.path.dirname(__file__), "prompts_config.json")
        with open(config_path, "r") as f:
            config = json.load(f)
            model_options = list(config["model_logic"].keys())

        return {
            "required": {
                "user_idea": ("STRING", {"multiline": True, "default": "A stunning model in a futuristic outfit"}),
                "target_model": (model_options, {"default": "Flux.1 / Flux.2"}),
                "ollama_url": ("STRING", {"default": "http://localhost:11434"}),
                "ollama_model": ("STRING", {"default": "llama3"}),
                "seed": ("INT", {"default": 0, "min": 0, "max": 0xffffffffffffffff}),
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("engineered_prompt",)
    FUNCTION = "generate_prompt"
    CATEGORY = "FashionArchitect"

    def generate_prompt(self, user_idea, target_model, ollama_url, ollama_model, seed):
        config_path = os.path.join(os.path.dirname(__file__), "prompts_config.json")
        with open(config_path, "r") as f:
            config = json.load(f)

        base_prompt = config["base_system_prompt"]
        specific_logic = config["model_logic"].get(target_model, "")
        
        # Construct the final system instruction for Ollama
        system_instruction = f"{base_prompt}\n\nTARGET MODEL LOGIC:\n{specific_logic}\n\nFinal Output Requirement: Return ONLY the final engineered prompt string. No conversational filler."

        prompt_payload = {
            "model": ollama_model,
            "prompt": f"System: {system_instruction}\n\nUser Request: {user_idea}",
            "stream": False
        }

        try:
            response = requests.post(f"{ollama_url}/api/generate", json=prompt_payload, timeout=30)
            response.raise_for_status()
            result = response.json()
            engineered_prompt = result.get("response", "Error: No response from Ollama").strip()
        except Exception as e:
            engineered_prompt = f"Error calling Ollama: {str(e)}"

        return (engineered_prompt,)

NODE_CLASS_MAPPINGS = {
    "FashionPromptArchitect": FashionPromptArchitect
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "FashionPromptArchitect": "👠 Fashion Prompt Architect"
}
