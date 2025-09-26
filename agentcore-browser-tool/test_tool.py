#!/usr/bin/env python3
"""
Test script for AWS AgentCore Browser Tool
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import importlib.util
spec = importlib.util.spec_from_file_location("agentcore_browser_tool", "tools/agentcore-browser-tool.py")
agentcore_browser_tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(agentcore_browser_tool)
AgentcoreBrowserToolTool = agentcore_browser_tool.AgentcoreBrowserToolTool

def test_aws_credentials():
    """Test AWS credentials"""
    print("Testing AWS credentials...")
    try:
        import boto3
        session = boto3.Session()
        credentials = session.get_credentials()
        if credentials:
            print("✅ AWS credentials found")
            print(f"Region: {session.region_name}")
            return True
        else:
            print("❌ AWS credentials not found")
            return False
    except Exception as e:
        print(f"❌ AWS credentials test failed: {e}")
        return False

def test_browse_url():
    """Test browsing a URL"""
    print("\nTesting browse_url action...")
    tool = AgentcoreBrowserToolTool()
    
    parameters = {
        "action": "browse_url",
        "url": "https://httpbin.org/html",
        "wait_time": 3
    }
    
    try:
        for message in tool._invoke(parameters):
            result = message.message
            print(f"Result: {result}")
            if result.get('success'):
                print("✅ browse_url test passed")
            else:
                print(f"❌ browse_url test failed: {result.get('error')}")
    except Exception as e:
        print(f"❌ browse_url test failed with exception: {e}")

def test_search_web():
    """Test web search"""
    print("\nTesting search_web action...")
    tool = AgentcoreBrowserToolTool()
    
    parameters = {
        "action": "search_web",
        "query": "AWS Bedrock",
        "wait_time": 5
    }
    
    try:
        for message in tool._invoke(parameters):
            result = message.message
            print(f"Result: {result}")
            if result.get('success'):
                print("✅ search_web test passed")
                print(f"Found {len(result.get('results', []))} search results")
            else:
                print(f"❌ search_web test failed: {result.get('error')}")
    except Exception as e:
        print(f"❌ search_web test failed with exception: {e}")

def test_execute_script():
    """Test JavaScript execution"""
    print("\nTesting execute_script action...")
    tool = AgentcoreBrowserToolTool()
    
    parameters = {
        "action": "execute_script",
        "url": "https://httpbin.org/html",
        "script": "return document.title;",
        "wait_time": 3
    }
    
    try:
        for message in tool._invoke(parameters):
            result = message.message
            if result.get('success'):
                print("✅ execute_script test passed")
                print(f"Script result: {result.get('result')}")
            else:
                print(f"❌ execute_script test failed: {result.get('error')}")
    except Exception as e:
        print(f"❌ execute_script test failed with exception: {e}")

def test_extract_content():
    """Test content extraction"""
    print("\nTesting extract_content action...")
    tool = AgentcoreBrowserToolTool()
    
    parameters = {
        "action": "extract_content",
        "url": "https://httpbin.org/html",
        "wait_time": 3
    }
    
    try:
        for message in tool._invoke(parameters):
            result = message.message
            if result.get('success'):
                print("✅ extract_content test passed")
                content = result.get('content', {})
                print(f"Title: {content.get('title')}")
                print(f"Headings: {len(content.get('headings', []))}")
                print(f"Links: {len(content.get('links', []))}")
            else:
                print(f"❌ extract_content test failed: {result.get('error')}")
    except Exception as e:
        print(f"❌ extract_content test failed with exception: {e}")

if __name__ == "__main__":
    print("Starting AWS AgentCore Browser Tool tests...\n")
    
    # Check AWS credentials first
    if not test_aws_credentials():
        print("\n❌ AWS credentials not configured. Please run 'aws configure' or set environment variables.")
        print("Required environment variables:")
        print("- AWS_ACCESS_KEY_ID")
        print("- AWS_SECRET_ACCESS_KEY") 
        print("- AWS_DEFAULT_REGION (optional, defaults to us-west-2)")
        sys.exit(1)
    
    # Run tests
    test_browse_url()
    test_search_web()
    test_execute_script()
    test_extract_content()
    
    print("\nTests completed!")