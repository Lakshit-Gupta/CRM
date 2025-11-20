"""
Quick test runner script
Run this to execute all tests
"""
import subprocess
import sys

def run_tests():
    """Run pytest with nice output"""
    print("=" * 60)
    print("Running Flask Backend Test Suite")
    print("=" * 60)
    print()
    
    # Run pytest
    result = subprocess.run(
        [sys.executable, '-m', 'pytest', '-v', '--tb=short'],
        cwd='.',
        capture_output=False
    )
    
    print()
    print("=" * 60)
    if result.returncode == 0:
        print("✅ All tests passed!")
    else:
        print("⚠️  Some tests failed. Check output above.")
    print("=" * 60)
    
    return result.returncode

if __name__ == '__main__':
    sys.exit(run_tests())
