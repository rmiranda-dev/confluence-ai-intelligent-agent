"""
Import Test Script
==================
Verifies that shared-core modules can be imported correctly.

Run this script to ensure the Python environment is set up properly.
"""

import sys
import os

# Add shared-core to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'shared-core')))

def test_imports():
    """Test that all shared-core modules can be imported."""
    
    print("🔍 Testing shared-core module imports...\n")
    
    tests_passed = 0
    tests_failed = 0
    
    # Test 1: Check shared-core path exists
    shared_core_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'shared-core'))
    if os.path.exists(shared_core_path):
        print(f"✅ shared-core directory exists at: {shared_core_path}")
        tests_passed += 1
    else:
        print(f"❌ shared-core directory not found at: {shared_core_path}")
        tests_failed += 1
    
    # Test 2: Import content_analysis
    try:
        from content_analysis import __version__
        print(f"✅ content_analysis module imported (v{__version__})")
        tests_passed += 1
    except ImportError as e:
        print(f"❌ Failed to import content_analysis: {e}")
        tests_failed += 1
    
    # Test 3: Import link_detection
    try:
        from link_detection import __version__
        print(f"✅ link_detection module imported (v{__version__})")
        tests_passed += 1
    except ImportError as e:
        print(f"❌ Failed to import link_detection: {e}")
        tests_failed += 1
    
    # Test 4: Import recommendations
    try:
        from recommendations import __version__
        print(f"✅ recommendations module imported (v{__version__})")
        tests_passed += 1
    except ImportError as e:
        print(f"❌ Failed to import recommendations: {e}")
        tests_failed += 1
    
    # Test 5: Import utils
    try:
        from utils import __version__
        print(f"✅ utils module imported (v{__version__})")
        tests_passed += 1
    except ImportError as e:
        print(f"❌ Failed to import utils: {e}")
        tests_failed += 1
    
    # Test 6: Check environment variables
    try:
        from dotenv import load_dotenv
        load_dotenv()
        github_token = os.getenv("GITHUB_TOKEN")
        if github_token:
            print(f"✅ Environment variables loaded (GitHub token: {github_token[:10]}...)")
            tests_passed += 1
        else:
            print("⚠️  GitHub token not found in .env file")
            tests_failed += 1
    except Exception as e:
        print(f"❌ Failed to load environment variables: {e}")
        tests_failed += 1
    
    # Test 7: Check key dependencies
    try:
        import openai
        import fastapi
        from bs4 import BeautifulSoup  # beautifulsoup4 imports as bs4
        print(f"✅ Key dependencies available (openai, fastapi, beautifulsoup4)")
        tests_passed += 1
    except ImportError as e:
        print(f"❌ Missing key dependencies: {e}")
        tests_failed += 1
    
    # Summary
    print(f"\n{'='*50}")
    print(f"Tests Passed: {tests_passed}")
    print(f"Tests Failed: {tests_failed}")
    
    if tests_failed == 0:
        print("\n🎉 All tests passed! Environment is ready for development.")
        return True
    else:
        print(f"\n⚠️  {tests_failed} test(s) failed. Please fix the issues above.")
        return False


if __name__ == "__main__":
    success = test_imports()
    sys.exit(0 if success else 1)
