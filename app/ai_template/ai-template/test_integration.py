"""
Test script to verify the integration between neural processor and existing microservice
"""
import json
from pathlib import Path
from integration_layer import GrapesJSNeuralIntegration
from enhanced_main import main
import subprocess
import sys
import os

def create_test_stub():
    """Create a test stub.json file with GrapesJS structure"""
    test_data = {
        "pages": [
            {
                "frames": [
                    {
                        "component": {
                            "type": "wrapper",
                            "components": [
                                {
                                    "type": "text",
                                    "content": "Welcome to our site",
                                    "style": {"padding": "20px", "font-size": "24px", "text-align": "center"}
                                },
                                {
                                    "type": "button",
                                    "content": "Click me",
                                    "attributes": {"class": "btn"},
                                    "style": {"padding": "10px 20px", "background": "#007bff", "color": "white", "border": "none", "border-radius": "4px"}
                                }
                            ],
                            "style": {
                                "background": "#ffffff",
                                "min-height": "100vh",
                                "padding": "20px"
                            }
                        }
                    }
                ]
            }
        ],
        "styles": [
            {
                "selectors": [".btn"],
                "style": {"cursor": "pointer", "margin": "10px"}
            }
        ]
    }

    with open("test_stub.json", "w", encoding="utf-8") as f:
        json.dump(test_data, f, indent=2, ensure_ascii=False)

    print("[SUCCESS] Test stub.json created")

def test_neural_processing():
    """Test the neural processing functionality"""
    print("\n[TEST] Testing neural processing...")

    integration = GrapesJSNeuralIntegration()

    # Load test data
    with open("test_stub.json", "r", encoding="utf-8") as f:
        test_data = json.load(f)

    # Test various commands
    commands = [
        "Add a header with navigation",
        "Change background to gradient blue",
        "Add a footer with copyright",
        "Increase text size and change color to red"
    ]

    for command in commands:
        print(f"\n  Processing command: '{command}'")
        result = integration.process_json_request(test_data, command)

        # Verify the result structure
        assert "pages" in result, "Result should contain pages"
        print(f"  [SUCCESS] Command processed successfully, pages: {len(result.get('pages', []))}")

    print("[SUCCESS] All neural processing tests passed")

def test_api_server():
    """Test the API server"""
    print("\n[TEST] Testing API server...")

    # We won't actually start the server in this test, but we'll verify the endpoints work
    from api_server import app
    app.config['TESTING'] = True

    with app.test_client() as client:
        # Test health endpoint
        response = client.get('/health')
        assert response.status_code == 200
        data = response.get_json()
        assert data['status'] == 'healthy'
        print("  [SUCCESS] Health endpoint works")

        # Test processing endpoint
        test_payload = {
            "grapesjs_json": {
                "pages": [{
                    "frames": [{
                        "component": {
                            "type": "wrapper",
                            "components": [{"type": "text", "content": "Test"}]
                        }
                    }]
                }]
            },
            "user_command": "Add a header"
        }

        response = client.post('/process',
                              json=test_payload,
                              content_type='application/json')
        assert response.status_code == 200
        data = response.get_json()
        assert data['success'] is True
        print("  [SUCCESS] Processing endpoint works")

        # Test modify endpoint with HTML/CSS format
        html_css_payload = {
            "html": "<div>Test</div>",
            "css": "div { color: red; }",
            "user_command": "Change color to blue"
        }

        response = client.post('/modify',
                              json=html_css_payload,
                              content_type='application/json')
        assert response.status_code == 200
        data = response.get_json()
        assert 'html' in data and 'css' in data
        print("  [SUCCESS] Modify endpoint works with HTML/CSS format")

def test_enhanced_main():
    """Test the enhanced main script"""
    print("\n[TEST] Testing enhanced main script...")

    # Run the enhanced main with neural processing
    cmd = [
        sys.executable, "enhanced_main.py",
        "--input", "test_stub.json",
        "--output", "test_output.html",
        "--command", "Add a header and change background to gradient blue",
        "--neural"
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"[ERROR] Main script failed: {result.stderr}")
        return False

    # Check if output files were created
    output_html = Path("test_output.html")
    output_json = Path("test_output_processed.json")

    if output_html.exists():
        print("  [SUCCESS] HTML output file created")
        with open(output_html, 'r', encoding='utf-8') as f:
            content = f.read()
            assert '<!DOCTYPE html>' in content, "Should contain valid HTML"
    else:
        print("  [ERROR] HTML output file not created")
        return False

    if output_json.exists():
        print("  [SUCCESS] Processed JSON file created")
        with open(output_json, 'r', encoding='utf-8') as f:
            data = json.load(f)
            # The processed data should have been modified by the neural processor
            assert 'pages' in data, "Should contain pages structure"
    else:
        print("  [ERROR] Processed JSON file not created")
        return False

    print("[SUCCESS] Enhanced main script test passed")
    return True

def run_all_tests():
    """Run all tests"""
    print("[START] Starting integration tests...")

    # Create test data
    create_test_stub()

    # Run tests
    test_neural_processing()
    test_api_server()
    success = test_enhanced_main()

    if success:
        print("\n[SUCCESS] All tests passed! Neural processor successfully integrated with existing microservice.")
    else:
        print("\n[ERROR] Some tests failed.")
        return False

    # Cleanup
    for file in ["test_stub.json", "test_output.html", "test_output_processed.json"]:
        Path(file).unlink(missing_ok=True)

    print("[CLEANUP] Test files cleaned up.")
    return True

if __name__ == "__main__":
    run_all_tests()