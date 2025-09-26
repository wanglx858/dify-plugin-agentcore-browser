# AWS AgentCore Browser Tool Usage Guide

## Overview

The AWS AgentCore Browser Tool is a Dify plugin that provides AI agents with web browsing capabilities using AWS's managed browser infrastructure. It implements the standard AWS Bedrock AgentCore Browser functionality for reliable and scalable web automation.

## Quick Start

### 1. Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Or use the install script
./install.sh
```

### 2. AWS Configuration

Configure AWS credentials:

```bash
# Option 1: Using AWS CLI
aws configure

# Option 2: Environment variables
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=us-west-2
```

### 3. Dify Configuration

Copy `.env.example` to `.env` and configure:

```bash
cp .env.example .env
```

Edit `.env` with your Dify debug settings:
```
INSTALL_METHOD=remote
REMOTE_INSTALL_URL=your-dify-instance:5003
REMOTE_INSTALL_KEY=your-debug-key
AWS_DEFAULT_REGION=us-west-2
```

### 3. Run the Plugin

```bash
python -m main
```

## Actions and Parameters

### 1. browse_url

Navigate to a webpage and extract its content.

**Parameters:**
- `action`: "browse_url"
- `url`: Target URL (required)
- `wait_time`: Seconds to wait for page load (optional, default: 3)

**Example:**
```json
{
  "action": "browse_url",
  "url": "https://example.com",
  "wait_time": 5
}
```

**Response:**
```json
{
  "success": true,
  "title": "Example Domain",
  "url": "https://example.com",
  "content": "Example Domain This domain is for use in illustrative examples...",
  "status": "Page loaded successfully"
}
```

### 2. search_web

Perform web searches using Google.

**Parameters:**
- `action`: "search_web"
- `query`: Search query (required)
- `wait_time`: Seconds to wait for results (optional, default: 3)

**Example:**
```json
{
  "action": "search_web",
  "query": "artificial intelligence latest news",
  "wait_time": 5
}
```

**Response:**
```json
{
  "success": true,
  "query": "artificial intelligence latest news",
  "results": [
    {
      "title": "Latest AI News - TechCrunch",
      "url": "https://techcrunch.com/category/artificial-intelligence/",
      "snippet": "Stay up to date with the latest artificial intelligence news..."
    }
  ],
  "status": "Found 10 search results"
}
```

### 3. take_screenshot

Capture a screenshot of a webpage.

**Parameters:**
- `action`: "take_screenshot"
- `url`: Target URL (required)
- `wait_time`: Seconds to wait before screenshot (optional, default: 3)

**Example:**
```json
{
  "action": "take_screenshot",
  "url": "https://example.com"
}
```

**Response:**
```json
{
  "success": true,
  "url": "https://example.com",
  "screenshot": "iVBORw0KGgoAAAANSUhEUgAA...", // base64 encoded image
  "status": "Screenshot captured successfully"
}
```

### 4. extract_content

Extract structured content from a webpage.

**Parameters:**
- `action`: "extract_content"
- `url`: Target URL (required)
- `wait_time`: Seconds to wait for page load (optional, default: 3)

**Example:**
```json
{
  "action": "extract_content",
  "url": "https://example.com"
}
```

**Response:**
```json
{
  "success": true,
  "content": {
    "title": "Example Domain",
    "url": "https://example.com",
    "headings": [
      {"level": 1, "text": "Example Domain"}
    ],
    "links": [
      {"text": "More information...", "url": "https://www.iana.org/domains/example"}
    ],
    "images": [
      {"src": "https://example.com/image.jpg", "alt": "Example image"}
    ],
    "text_content": "Example Domain This domain is for use..."
  },
  "status": "Content extracted successfully"
}
```

### 5. fill_form

Fill out forms on webpages.

**Parameters:**
- `action`: "fill_form"
- `url`: Target URL with form (required)
- `form_data`: JSON string with field names and values (required)
- `wait_time`: Seconds to wait for page load (optional, default: 3)

**Example:**
```json
{
  "action": "fill_form",
  "url": "https://example.com/contact",
  "form_data": "{\"name\": \"John Doe\", \"email\": \"john@example.com\", \"message\": \"Hello world\"}"
}
```

**Response:**
```json
{
  "success": true,
  "filled_fields": ["name", "email", "message"],
  "errors": [],
  "status": "Filled 3 fields, 0 errors"
}
```

### 6. execute_script

Execute JavaScript code on a webpage.

**Parameters:**
- `action`: "execute_script"
- `url`: Target URL (optional, if not provided, executes on current page)
- `script`: JavaScript code to execute (required)
- `wait_time`: Seconds to wait for page load (optional, default: 3)

**Example:**
```json
{
  "action": "execute_script",
  "url": "https://example.com",
  "script": "return document.querySelectorAll('a').length;"
}
```

**Response:**
```json
{
  "success": true,
  "result": 25,
  "status": "Script executed successfully"
}
```

## Error Handling

All actions return a consistent error format:

```json
{
  "success": false,
  "error": "Error description",
  "status": "Error occurred during operation"
}
```

## Common Use Cases

### 1. Research and Information Gathering
```json
{
  "action": "search_web",
  "query": "latest developments in quantum computing 2024"
}
```

### 2. Website Content Analysis
```json
{
  "action": "extract_content",
  "url": "https://company.com/about"
}
```

### 3. Visual Documentation
```json
{
  "action": "take_screenshot",
  "url": "https://dashboard.example.com"
}
```

### 4. Form Automation
```json
{
  "action": "fill_form",
  "url": "https://forms.example.com/contact",
  "form_data": "{\"name\": \"AI Assistant\", \"inquiry\": \"Product information request\"}"
}
```

## Limitations

- Screenshots are returned as base64 encoded PNG images
- Text content is truncated at 5000 characters for browse_url and 3000 for extract_content
- Search results are limited to top 10 results
- Form filling supports input, textarea, and select elements
- Requires Chrome/Chromium browser
- JavaScript-heavy sites may require longer wait times

## Troubleshooting

### Chrome Driver Issues
If you encounter Chrome driver issues:
1. Ensure Chrome is installed
2. Check internet connectivity
3. Try increasing wait_time parameter

### Memory Issues
For memory-intensive operations:
1. Increase the memory limit in manifest.yaml
2. Use shorter wait times when possible
3. Limit concurrent operations

### Network Issues
For network-related problems:
1. Check internet connectivity
2. Verify URLs are accessible
3. Consider proxy settings if behind corporate firewall