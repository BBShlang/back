import json
import requests
from typing import Dict, List, Any, Optional
import re
from collections import defaultdict
from openrouter_client import OpenRouterClient

class GrapesJSProcessor:
    """Main processor class that handles GrapesJS JSON modifications using OpenRouter API"""

    def __init__(self, api_key: Optional[str] = None, model: str = "mistralai/mistral-7b-instruct"):
        """
        Initialize the processor with OpenRouter API
        Args:
            api_key: OpenRouter API key (if not provided, will try to load from environment)
            model: Model to use for processing (default: mistralai/mistral-7b-instruct
            )
        """
        self.model = model
        self.client = OpenRouterClient(api_key)

        print("[INFO] Neural processor initialized with OpenRouter API")

    def _create_prompt(self, grapesjs_json: Dict[str, Any], user_command: str) -> str:
        """
        Create a prompt for the OpenRouter API
        Args:
            grapesjs_json: The current GrapesJS structure
            user_command: User's instruction for modification
        Returns:
            A formatted prompt string
        """
        current_structure = json.dumps(grapesjs_json, ensure_ascii=False, indent=2)

        prompt = f"""
You are an expert in GrapesJS page editor. Your task is to modify the provided GrapesJS JSON structure according to the user's instruction.

Current GrapesJS structure:
```json
{current_structure}
```

User's instruction: {user_command}

Instructions for modification:
1. Preserve all existing elements unless specifically requested to change them
2. Add new elements as requested by the user
3. Modify styles as requested by the user
4. Maintain the GrapesJS JSON format and structure
5. Return only the modified JSON structure without any additional text or explanations
6. Make sure the returned JSON is valid and can be parsed by GrapesJS

Important: Return only the JSON structure without any surrounding text or explanations.
"""
        return prompt

    def _call_openrouter_api(self, prompt: str) -> str:
        """
        Call the OpenRouter API with the given prompt using OpenRouterClient
        Args:
            prompt: The prompt to send to the API
        Returns:
            Response from the API
        """
        messages = [
            {"role": "user", "content": prompt}
        ]

        response = self.client.chat_completion(
            model=self.model,
            messages=messages,
            temperature=0.3,
            max_tokens=2000
        )

        return response['choices'][0]['message']['content']

    def _extract_json_from_response(self, response: str) -> Dict[str, Any]:
        """
        Extract JSON from the API response
        Args:
            response: The raw response from the API
        Returns:
            Parsed JSON structure
        """
        # Try to find JSON in markdown blocks
        json_match = re.search(r'```(?:json)?\s*({.*?})\s*```', response, re.DOTALL)

        if json_match:
            json_str = json_match.group(1)
        else:
            # If no markdown blocks, try to parse the entire response
            json_str = response.strip()

        try:
            return json.loads(json_str)
        except json.JSONDecodeError:
            # If parsing fails, return original structure
            print(f"[ERROR] Failed to parse JSON response: {response}")
            raise ValueError("Invalid JSON response from OpenRouter API")

    def process_request(self, grapesjs_json: Dict[str, Any], user_command: str) -> Dict[str, Any]:
        """
        Process a user command and modify the GrapesJS JSON structure using OpenRouter API
        Args:
            grapesjs_json: The GrapesJS structure to modify
            user_command: User's instruction for modification
        Returns:
            Modified GrapesJS structure
        """
        # Create the prompt
        prompt = self._create_prompt(grapesjs_json, user_command)

        # Call the OpenRouter API
        response = self._call_openrouter_api(prompt)

        # Extract and return the modified JSON
        modified_json = self._extract_json_from_response(response)

        return modified_json

    def save_model(self, path: str):
        """Save the model (not applicable for API-based processing)"""
        print("API-based processor does not support local model saving")

    def train(self, training_data: List[Dict], epochs: int = 10):
        """Train the model (not applicable for API-based processing)"""
        print("API-based processor does not support local training")


# Enhanced version with functionality from openrouter_grapesjs_processor.py
class OpenRouterGrapesJSProcessor(GrapesJSProcessor):
    """
    Enhanced processor class with additional functionality from openrouter_grapesjs_processor.py
    """

    def __init__(self, api_key: Optional[str] = None, model: str = "mistralai/mistral-7b-instruct"):
        """
        Initialize the enhanced processor with OpenRouter API
        Args:
            api_key: OpenRouter API key (if not provided, will try to load from environment)
            model: Model to use for processing (default: mistralai/mistral-7b-instruct)
        """
        super().__init__(api_key, model)
        print("[INFO] Enhanced neural processor initialized with OpenRouter API")

    def _create_prompt(self, grapesjs_json: Dict[str, Any], user_command: str) -> str:
        """
        Create an enhanced prompt for the OpenRouter API based on improved version
        Args:
            grapesjs_json: The current GrapesJS structure
            user_command: User's instruction for modification
        Returns:
            A formatted prompt string
        """
        current_structure = json.dumps(grapesjs_json, ensure_ascii=False, indent=2)

        prompt = f"""
Ты - специализированный ассистент для редактора страниц GrapesJS.
Твоя задача - модифицировать JSON структуру GrapesJS согласно команде пользователя.

Current GrapesJS structure:
```json
{current_structure}
```

User's instruction: {user_command}

Instructions for modification:
1. Preserve all existing elements unless specifically requested to change them
2. Add new elements as requested by the user
3. Modify styles as requested by the user
4. Maintain the GrapesJS JSON format and structure
5. Return only the modified JSON structure without any additional text or explanations
6. Make sure the returned JSON is valid and can be parsed by GrapesJS

Important: Return only the JSON structure without any surrounding text or explanations.
"""
        return prompt

    def _parse_response(self, response: str, original_json: Dict[str, Any]) -> Dict[str, Any]:
        """
        Enhanced parsing of API response with fallback mechanism
        Args:
            response: Response from API
            original_json: Original JSON as fallback
        Returns:
            Parsed JSON structure or original if parsing fails
        """
        # Try to extract JSON from response (improved version with fallback)
        json_match = re.search(r'```(?:json)?\s*({.*?})\s*```', response, re.DOTALL)

        if json_match:
            json_str = json_match.group(1)
        else:
            # If no markdown blocks, try to parse the entire response
            json_str = response.strip()

        try:
            # Try to parse JSON
            parsed_json = json.loads(json_str)
            return parsed_json
        except json.JSONDecodeError:
            # If parsing fails, return original JSON and log error
            print(f"Error parsing JSON response from OpenRouter: {response}")
            return original_json

    def process_request(self, grapesjs_json: Dict[str, Any], user_command: str) -> Dict[str, Any]:
        """
        Process a user command and modify the GrapesJS JSON structure using OpenRouter API
        with enhanced error handling
        Args:
            grapesjs_json: The GrapesJS structure to modify
            user_command: User's instruction for modification
        Returns:
            Modified GrapesJS structure
        """
        try:
            # Create the prompt
            prompt = self._create_prompt(grapesjs_json, user_command)

            # Call the OpenRouter API
            response = self._call_openrouter_api(prompt)

            # Extract and return the modified JSON
            modified_json = self._parse_response(response, grapesjs_json)

            return modified_json
        except Exception as e:
            print(f"Error during processing: {e}")
            # Return original JSON if processing fails
            return grapesjs_json


# Example usage
if __name__ == "__main__":
    # Create processor instance - you need to set your API key
    try:
        processor = GrapesJSProcessor()

        # Example GrapesJS JSON structure (simplified)
        sample_json = {
            "pages": [
                {
                    "frames": [
                        {
                            "component": {
                                "type": "wrapper",
                                "components": [
                                    {
                                        "type": "text",
                                        "content": "Hello World",
                                        "style": {"padding": "20px"}
                                    }
                                ],
                                "style": {
                                    "background": "#ffffff",
                                    "min-height": "100vh"
                                }
                            }
                        }
                    ]
                }
            ],
            "styles": [],
            "assets": []
        }

        # Example user command
        user_command = "Add a header with navigation and change background to gradient blue"

        # Process the request
        result = processor.process_request(sample_json, user_command)

        # Print the result
        print("Modified GrapesJS JSON:")
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except ValueError as e:
        print(f"Configuration error: {e}")
        print("Please set your OPENROUTER_API_KEY environment variable or provide an API key directly")