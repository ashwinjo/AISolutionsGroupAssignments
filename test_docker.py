#!/usr/bin/env python3
"""
Test script for Docker deployment of LLM Response Evaluator
"""

import requests
import time
import subprocess
import sys

def check_docker_installed():
    """Check if Docker is installed and running"""
    try:
        result = subprocess.run(['docker', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Docker is installed: {result.stdout.strip()}")
            return True
        else:
            print("❌ Docker is not installed or not working")
            return False
    except FileNotFoundError:
        print("❌ Docker is not installed")
        return False

def check_docker_compose_installed():
    """Check if Docker Compose is installed"""
    try:
        result = subprocess.run(['docker-compose', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Docker Compose is installed: {result.stdout.strip()}")
            return True
        else:
            print("❌ Docker Compose is not installed or not working")
            return False
    except FileNotFoundError:
        print("❌ Docker Compose is not installed")
        return False

def check_dockerfile_exists():
    """Check if Dockerfile exists"""
    import os
    if os.path.exists('Dockerfile'):
        print("✅ Dockerfile exists")
        return True
    else:
        print("❌ Dockerfile not found")
        return False

def check_docker_compose_file():
    """Check if docker-compose.yml exists"""
    import os
    if os.path.exists('docker-compose.yml'):
        print("✅ docker-compose.yml exists")
        return True
    else:
        print("❌ docker-compose.yml not found")
        return False

def check_scripts_exist():
    """Check if Docker scripts exist"""
    import os
    scripts = ['docker-build.sh', 'docker-run.sh', 'docker-compose-run.sh', 'docker-start.sh']
    all_exist = True
    
    for script in scripts:
        if os.path.exists(script):
            print(f"✅ {script} exists")
        else:
            print(f"❌ {script} not found")
            all_exist = False
    
    return all_exist

def main():
    """Main test function"""
    print("🐳 Testing Docker Setup for LLM Response Evaluator")
    print("=" * 60)
    
    # Check prerequisites
    print("\n1. Checking Docker Prerequisites...")
    docker_ok = check_docker_installed()
    compose_ok = check_docker_compose_installed()
    
    print("\n2. Checking Docker Files...")
    dockerfile_ok = check_dockerfile_exists()
    compose_file_ok = check_docker_compose_file()
    scripts_ok = check_scripts_exist()
    
    # Summary
    print("\n" + "=" * 60)
    if all([docker_ok, compose_ok, dockerfile_ok, compose_file_ok, scripts_ok]):
        print("🎉 Docker setup is complete and ready!")
        print("\n🚀 To build and run the application:")
        print("   ./docker-build.sh")
        print("   ./docker-run.sh YOUR_OPENAI_API_KEY")
        print("\n🐳 Or use Docker Compose:")
        print("   ./docker-compose-run.sh YOUR_OPENAI_API_KEY")
        print("\n💡 Make sure to replace YOUR_OPENAI_API_KEY with your actual key")
        return True
    else:
        print("❌ Docker setup is incomplete!")
        print("\n🔧 Please ensure all prerequisites are installed:")
        if not docker_ok:
            print("   - Install Docker: https://docs.docker.com/get-docker/")
        if not compose_ok:
            print("   - Install Docker Compose: https://docs.docker.com/compose/install/")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
