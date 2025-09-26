## AgentCore Browser Tool

**Author:** wanglx
**Version:** 0.0.1
**Type:** tool

### Description

AWS Bedrock AgentCore Browser Tool is a Dify plugin that provides AI agents with web browsing capabilities using AWS's managed browser infrastructure. This tool implements the standard AWS Bedrock AgentCore Browser functionality, enabling reliable and scalable web automation.

### Features

- **AWS Managed Browser Sessions**: Uses AWS's cloud-based browser infrastructure
- **Web Browsing**: Navigate to any URL and extract page content
- **Web Search**: Perform Google searches and retrieve search results
- **Content Extraction**: Extract structured content including headings, links, images, and text
- **Screenshot Capture**: Take screenshots of web pages
- **Form Interaction**: Fill out web forms automatically
- **JavaScript Execution**: Execute custom JavaScript code on web pages
- **Scalable & Reliable**: Built on AWS infrastructure for enterprise-grade reliability

### Supported Actions

1. **browse_url**: Visit a webpage and extract its content
2. **search_web**: Perform web searches using Google
3. **take_screenshot**: Capture screenshots of web pages
4. **extract_content**: Extract structured content from web pages
5. **fill_form**: Fill out forms on web pages
6. **execute_script**: Execute JavaScript code on web pages

### Parameters

- **action** (required): The action to perform (browse_url, search_web, take_screenshot, extract_content, fill_form, execute_script)
- **url** (optional): Target URL for most actions
- **query** (optional): Search query for web search
- **form_data** (optional): JSON string containing form field data
- **script** (optional): JavaScript code to execute
- **wait_time** (optional): Time to wait for page loading (default: 3 seconds)

### Prerequisites

- AWS credentials configured (via AWS CLI, environment variables, or IAM roles)
- Access to AWS Bedrock AgentCore service
- Appropriate AWS permissions for browser operations

### Usage Examples

#### Browse a webpage:
```json
{
  "action": "browse_url",
  "url": "https://example.com",
  "wait_time": 5
}
```

#### Search the web:
```json
{
  "action": "search_web",
  "query": "artificial intelligence news",
  "wait_time": 3
}
```

#### Take a screenshot:
```json
{
  "action": "take_screenshot",
  "url": "https://example.com"
}
```

#### Extract structured content:
```json
{
  "action": "extract_content",
  "url": "https://example.com"
}
```

#### Fill a form:
```json
{
  "action": "fill_form",
  "url": "https://example.com/contact",
  "form_data": "{\"name\": \"John Doe\", \"email\": \"john@example.com\"}"
}
```

#### Execute JavaScript:
```json
{
  "action": "execute_script",
  "url": "https://example.com",
  "script": "return document.querySelectorAll('a').length;"
}
```

### Requirements

- AWS account with Bedrock AgentCore access
- AWS credentials configured
- Internet connection for web operations
- Python 3.10+

### Installation

1. Install dependencies: `pip install -r requirements.txt`
2. Configure AWS credentials:
   ```bash
   aws configure
   # OR set environment variables:
   export AWS_ACCESS_KEY_ID=your_access_key
   export AWS_SECRET_ACCESS_KEY=your_secret_key
   export AWS_DEFAULT_REGION=us-west-2
   ```
3. Configure environment variables in `.env` file
4. Run the plugin: `python -m main`



