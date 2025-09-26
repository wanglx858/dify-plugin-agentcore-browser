# AWS AgentCore Browser Tool - Dify 插件

## 项目概述

AWS AgentCore Browser Tool 是一个基于 AWS Bedrock AgentCore 服务的 Dify 插件，为 AI 智能体提供强大的网页浏览和自动化能力。该工具利用 AWS 托管的云端浏览器基础设施，实现可靠、可扩展的网页操作功能。

**作者**: wanglx  
**版本**: 0.0.1  
**类型**: Dify 工具插件

## 核心特性

### 🌐 六大核心功能
1. **网页浏览** (`browse_url`) - 访问任意网页并提取内容
2. **网络搜索** (`search_web`) - 执行 Google 搜索并获取结果
3. **内容提取** (`extract_content`) - 提取结构化网页内容
4. **截图功能** (`take_screenshot`) - 捕获网页截图
5. **表单填写** (`fill_form`) - 自动填写网页表单
6. **脚本执行** (`execute_script`) - 在网页上执行 JavaScript 代码

### ⚡ 技术优势
- **AWS 托管基础设施**: 基于 AWS 云端浏览器，企业级可靠性
- **Playwright 集成**: 使用 Playwright 通过 Chrome DevTools Protocol 通信
- **异步处理**: 支持高并发的网页操作
- **智能超时管理**: 针对不同操作优化的超时设置
- **错误恢复**: 完善的错误处理和资源清理机制

## 项目架构

### 📁 目录结构
```
agentcore-browser-tool/
├── tools/                          # 核心工具实现
│   ├── agentcore-browser-tool.py   # 主要工具逻辑
│   └── agentcore-browser-tool.yaml # 工具配置文件
├── provider/                       # 提供者配置
│   ├── agentcore-browser-tool.py   # 提供者实现
│   └── agentcore-browser-tool.yaml # 提供者配置
├── _assets/                        # 图标资源
│   ├── icon.svg                    # 浅色主题图标
│   └── icon-dark.svg              # 深色主题图标
├── 02-Agent-Core-browser-tool/     # AWS 官方示例代码
├── manifest.yaml                   # 插件清单文件
├── requirements.txt                # Python 依赖
├── main.py                        # 插件入口点
├── test_tool.py                   # 测试脚本
└── README.md                      # 英文文档
```

### 🏗️ 技术架构

```mermaid
graph TB
    A[Dify AI Agent] --> B[AgentCore Browser Tool]
    B --> C[AWS Bedrock AgentCore]
    C --> D[AWS 托管浏览器实例]
    D --> E[Chrome DevTools Protocol]
    E --> F[Playwright 客户端]
    F --> G[网页操作执行]
    
    subgraph "AWS 云基础设施"
        C
        D
    end
    
    subgraph "本地插件环境"
        B
        F
    end
```

## 核心实现原理

### 🔧 技术栈
- **Python 3.12+**: 主要开发语言
- **AWS Bedrock AgentCore**: AWS 托管浏览器服务
- **Playwright**: 浏览器自动化框架
- **Chrome DevTools Protocol (CDP)**: 浏览器通信协议
- **WebSocket**: 实时通信连接
- **Dify Plugin Framework**: 插件开发框架

### 🚀 工作流程

#### 1. 浏览器会话管理
```python
# 使用上下文管理器确保资源正确清理
with browser_session(region=self.region) as client:
    # 生成 WebSocket 连接信息
    ws_url, headers = client.generate_ws_headers()
    
    # 通过 Playwright 连接到远程浏览器
    with sync_playwright() as playwright:
        browser = playwright.chromium.connect_over_cdp(
            endpoint_url=ws_url,
            headers=headers
        )
```

#### 2. 网页操作执行
```python
# 获取浏览器上下文和页面
context = browser.contexts[0]
page = context.pages[0]

# 执行网页操作
page.goto(url, wait_until="domcontentloaded", timeout=60000)
page.locator('input[name="q"]').fill(query, timeout=10000)
```

#### 3. 数据提取与处理
```python
# 提取结构化内容
content = {
    "title": page.title(),
    "url": page.url,
    "headings": [h.inner_text() for h in page.locator('h1,h2,h3').all()],
    "links": [{"text": a.inner_text(), "url": a.get_attribute('href')} 
              for a in page.locator('a[href]').all()[:20]]
}
```

### 🔐 安全与认证

#### AWS 认证流程
1. **凭证检查**: 验证 AWS 访问密钥和区域配置
2. **会话创建**: 通过 Bedrock AgentCore 创建安全的浏览器会话
3. **WebSocket 认证**: 使用签名的 WebSocket 头进行安全连接
4. **资源隔离**: 每个会话在独立的容器环境中运行

#### 权限要求
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "bedrock-agentcore:StartBrowserSession",
        "bedrock-agentcore:StopBrowserSession",
        "bedrock-agentcore:GenerateWebSocketHeaders"
      ],
      "Resource": "*"
    }
  ]
}
```

## 功能详解

### 1. 网页浏览 (browse_url)
**功能**: 访问指定 URL 并提取页面内容
**应用场景**: 
- 获取网页文本内容
- 检查网站可访问性
- 提取页面基本信息

**参数**:
```json
{
  "action": "browse_url",
  "url": "https://example.com",
  "wait_time": 5
}
```

**返回数据**:
```json
{
  "success": true,
  "title": "页面标题",
  "url": "实际访问的URL",
  "content": "页面文本内容（限制5000字符）",
  "status": "Page loaded successfully"
}
```

### 2. 网络搜索 (search_web)
**功能**: 通过 Google 搜索引擎执行搜索查询
**应用场景**:
- 信息检索和研究
- 实时数据获取
- 竞品分析

**实现细节**:
- 自动处理 Google 搜索页面
- 智能等待搜索结果加载
- 提取前10个搜索结果
- 包含标题、链接和摘要信息

### 3. 内容提取 (extract_content)
**功能**: 提取网页的结构化内容
**提取内容**:
- 页面标题和URL
- 各级标题 (H1-H6)
- 链接列表（前20个）
- 图片信息（前10个）
- 清理后的文本内容

**数据结构**:
```json
{
  "content": {
    "title": "页面标题",
    "url": "页面URL",
    "headings": [{"level": 1, "text": "标题文本"}],
    "links": [{"text": "链接文本", "url": "链接地址"}],
    "images": [{"src": "图片地址", "alt": "替代文本"}],
    "text_content": "页面文本内容"
  }
}
```

### 4. 截图功能 (take_screenshot)
**功能**: 捕获网页的完整截图
**特性**:
- 全页面截图支持
- Base64 编码输出
- 高质量图像捕获

### 5. 表单填写 (fill_form)
**功能**: 自动填写网页表单
**支持的表单元素**:
- 文本输入框 (`input[type="text"]`)
- 文本域 (`textarea`)
- 选择框 (`select`)

**智能选择器**:
```python
selectors = [
    f"input[name='{field_name}']",
    f"input[id='{field_name}']",
    f"textarea[name='{field_name}']",
    f"textarea[id='{field_name}']",
    f"select[name='{field_name}']",
    f"select[id='{field_name}']"
]
```

### 6. 脚本执行 (execute_script)
**功能**: 在网页上执行自定义 JavaScript 代码
**应用场景**:
- 复杂的页面交互
- 数据提取和处理
- 页面状态检查

## 配置与部署

### 环境要求
- **Python**: 3.12 或更高版本
- **AWS 账户**: 具有 Bedrock AgentCore 访问权限
- **网络**: 稳定的互联网连接
- **内存**: 建议 256MB 以上

### 安装步骤

#### 1. 克隆项目
```bash
git clone <repository-url>
cd agentcore-browser-tool
```

#### 2. 安装依赖
```bash
pip install -r requirements.txt
```

#### 3. 配置 AWS 凭证
```bash
# 方式1: 使用 AWS CLI
aws configure

# 方式2: 环境变量
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=us-west-2
```

#### 4. 配置环境变量
```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 文件
AWS_DEFAULT_REGION=us-west-2
```

#### 5. 测试工具
```bash
python test_tool.py
```

### Dify 集成

#### 1. 插件安装
- 将插件文件夹放置在 Dify 插件目录
- 重启 Dify 服务
- 在 Dify 管理界面启用插件

#### 2. 工具配置
在 Dify 应用中添加 AgentCore Browser Tool：
```json
{
  "tool_name": "agentcore-browser-tool",
  "parameters": {
    "action": "browse_url",
    "url": "https://example.com"
  }
}
```

## 使用示例

### 基础网页浏览
```python
# 访问新闻网站
result = tool.invoke({
    "action": "browse_url",
    "url": "https://news.example.com",
    "wait_time": 5
})
```

### 搜索最新信息
```python
# 搜索AI相关新闻
result = tool.invoke({
    "action": "search_web",
    "query": "人工智能最新发展 2024",
    "wait_time": 3
})
```

### 提取结构化数据
```python
# 提取产品页面信息
result = tool.invoke({
    "action": "extract_content",
    "url": "https://product.example.com/item/123"
})
```

### 自动化表单填写
```python
# 填写联系表单
result = tool.invoke({
    "action": "fill_form",
    "url": "https://contact.example.com",
    "form_data": json.dumps({
        "name": "张三",
        "email": "zhangsan@example.com",
        "message": "产品咨询"
    })
})
```

## 错误处理与调试

### 常见错误及解决方案

#### 1. WebSocket 连接超时
**错误**: `Locator.fill: Timeout 30000ms exceeded`
**解决方案**:
- 检查网络连接
- 增加 `wait_time` 参数
- 验证目标网站可访问性

#### 2. AWS 认证失败
**错误**: `AWS credentials not found`
**解决方案**:
- 配置 AWS 凭证
- 检查 IAM 权限
- 验证区域设置

#### 3. 页面加载失败
**错误**: `Failed to browse URL`
**解决方案**:
- 检查 URL 格式
- 验证网站可访问性
- 增加超时时间

### 调试技巧

#### 1. 启用详细日志
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

#### 2. 测试网络连接
```bash
curl -I https://target-website.com
```

#### 3. 验证 AWS 配置
```bash
aws sts get-caller-identity
```

## 性能优化

### 1. 超时设置优化
- **页面导航**: 60秒超时
- **元素等待**: 15秒超时
- **操作执行**: 10秒超时

### 2. 资源管理
- 使用上下文管理器确保资源清理
- 及时关闭浏览器连接
- 限制内容提取长度

### 3. 并发处理
- 支持多个并发会话
- 独立的浏览器实例
- 无状态设计

## 安全考虑

### 1. 数据隐私
- 不存储用户浏览数据
- 会话结束后自动清理
- 遵循 AWS 安全标准

### 2. 访问控制
- IAM 权限最小化原则
- 区域级别的访问控制
- 审计日志记录

### 3. 网络安全
- HTTPS 强制加密
- WebSocket 安全连接
- 防止恶意脚本注入

## 扩展开发

### 添加新功能
1. 在 `AgentcoreBrowserToolTool` 类中添加新方法
2. 更新 YAML 配置文件中的参数定义
3. 在 `_invoke` 方法中添加新的 action 处理

### 自定义选择器
```python
def _custom_extract(self, url: str, selectors: dict) -> dict:
    """使用自定义选择器提取内容"""
    # 实现自定义提取逻辑
    pass
```

## 贡献指南

### 开发环境设置
1. Fork 项目仓库
2. 创建开发分支
3. 安装开发依赖
4. 运行测试套件

### 代码规范
- 遵循 PEP 8 编码规范
- 添加详细的文档字符串
- 编写单元测试
- 提交前运行代码检查

### 提交流程
1. 创建 Pull Request
2. 通过代码审查
3. 运行 CI/CD 测试
4. 合并到主分支

## 许可证

本项目采用 MIT 许可证，详见 LICENSE 文件。

## 联系方式

- **作者**: wanglx
- **项目地址**: [GitHub Repository]
- **问题反馈**: [Issues Page]
- **文档**: [Documentation Site]

---

*最后更新: 2024年12月*