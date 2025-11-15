"""
Neural Processing module for GrapesJS JSON structures with OpenRouter API
This module focuses solely on neural processing of GrapesJS JSON structures without
any microservice integration.
"""
import json
from typing import Dict, Any, Optional
from pathlib import Path
from jinja2 import Environment
from grapesjs_neural_processor import GrapesJSProcessor


class GrapesJSNeuralProcessor:
    """Neural processor for GrapesJS JSON structures using OpenRouter API"""

    def __init__(self, neural_processor: Optional[GrapesJSProcessor] = None):
        self.processor = neural_processor or GrapesJSProcessor()

    def process_json_request(self, grapesjs_json: Dict[str, Any], command: Optional[str] = None) -> Dict[str, Any]:
        """
        Process GrapesJS JSON with neural model using OpenRouter API
        Args:
            grapesjs_json: The GrapesJS structure to modify
            command: User's instruction for modification
        Returns:
            Modified GrapesJS structure
        """
        if command:
            # Process with neural model
            result = self.processor.process_request(grapesjs_json, command)
            return result
        else:
            # Return as-is if no command provided
            return grapesjs_json

    def convert_to_html_css(self, grapesjs_json: Dict[str, Any]) -> Dict[str, Any]:
        """
        Convert GrapesJS structure to HTML/CSS format using template processing
        """
        # This is a simple approach - extract content from components
        def extract_html_from_components(components, level=0):
            html_parts = []
            indent = "  " * level

            if not isinstance(components, list):
                components = [components]

            for comp in components:
                if isinstance(comp, dict):
                    tag = comp.get('tagName', self._get_default_tag(comp.get('type', 'div')))
                    content = comp.get('content', '')
                    attributes = comp.get('attributes', {})
                    style = comp.get('style', {})

                    # Build attributes string
                    attrs = []
                    for key, value in attributes.items():
                        if value is not None:
                            attrs.append(f'{key}="{value}"')

                    if style:
                        style_str = "; ".join([f"{k}: {v}" for k, v in style.items()])
                        attrs.append(f'style="{style_str}"')

                    attrs_str = " " + " ".join(attrs) if attrs else ""

                    # Process nested components
                    inner_content = content
                    if 'components' in comp and comp['components']:
                        inner_content += extract_html_from_components(comp['components'], level + 1)

                    html_parts.append(f"{indent}<{tag}{attrs_str}>{inner_content}</{tag}>")

            return "\n".join(html_parts)

        def extract_styles(styles_list):
            css_parts = []
            for style in styles_list:
                if isinstance(style, dict) and 'selectors' in style and 'style' in style:
                    selectors = style['selectors']
                    rules = style['style']
                    rule_str = "; ".join([f"{k}: {v}" for k, v in rules.items()])
                    css_parts.append(f"{' , '.join(selectors)} {{ {rule_str} }}")
            return "\n".join(css_parts)

        # Extract HTML
        html_content = ""
        if 'pages' in grapesjs_json and len(grapesjs_json['pages']) > 0:
            page = grapesjs_json['pages'][0]
            if 'frames' in page and len(page['frames']) > 0:
                frame = page['frames'][0]
                if 'component' in frame:
                    root_component = frame['component']
                    html_content = extract_html_from_components([root_component])

        # Extract CSS
        css_content = extract_styles(grapesjs_json.get('styles', []))

        # Generate final HTML using Jinja2 template
        template_str = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Generated Page</title>
  <style>{{ css|safe }}</style>
</head>
<body>{{ html|safe }}</body>
</html>"""

        env = Environment()
        template = env.from_string(template_str)
        html_output = template.render(css=css_content, html=html_content)

        return {
            'html': html_output,
            'css': css_content,
            'original_grapesjs_structure': grapesjs_json,
            'conversion_note': 'Converted from GrapesJS structure to HTML/CSS format using neural processing'
        }

    def _get_default_tag(self, comp_type: str) -> str:
        """Get appropriate HTML tag for component type"""
        tag_map = {
            'wrapper': 'div',
            'header': 'header',
            'footer': 'footer',
            'text': 'div',
            'image': 'img',
            'video': 'video',
            'button': 'button',
            'section': 'section',
            'row': 'div',
            'column': 'div',
            'link': 'a'
        }
        return tag_map.get(comp_type, 'div')


# Example usage
def example_neural_processing():
    """
    Example of neural processing of GrapesJS JSON structures
    """
    # Sample GrapesJS JSON structure
    sample_grapesjs_json = {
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
                                    "style": {"padding": "20px", "font-size": "24px"}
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
        "styles": [
            {
                "selectors": ["body"],
                "style": {"margin": "0", "font-family": "Arial, sans-serif"}
            }
        ]
    }

    # Create neural processor instance
    neural_processor = GrapesJSNeuralProcessor()

    # Simulate a user command
    user_command = "Add a header with navigation and change background to gradient blue"

    # Process the request
    result = neural_processor.process_json_request(sample_grapesjs_json, user_command)

    print("Processed GrapesJS JSON with neural model:")
    print(json.dumps(result, indent=2, ensure_ascii=False))

    # Convert to HTML/CSS format
    html_css_result = neural_processor.convert_to_html_css(result)

    print("\nConverted to HTML/CSS format:")
    print(json.dumps(html_css_result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    example_neural_processing()