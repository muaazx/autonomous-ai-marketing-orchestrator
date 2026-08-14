# 🎯 Autonomous AI Marketing Orchestrator

<div align="center">

[![n8n](https://img.shields.io/badge/n8n-v1.x+-2C3E50?style=flat-square&logo=n8n&logoColor=fff)](https://n8n.io)
[![Python](https://img.shields.io/badge/Python-3.10+-3776ab?style=flat-square&logo=python&logoColor=fff)](https://python.org)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT_4-412991?style=flat-square&logo=openai&logoColor=fff)](https://openai.com)
[![Google Cloud](https://img.shields.io/badge/Google_Cloud-Gemini_API-4285F4?style=flat-square&logo=google-cloud&logoColor=fff)](https://cloud.google.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen?style=flat-square)](CONTRIBUTING.md)

**🚀 End-to-End Multi-Agent Content Orchestration for Marketing Teams**

_Transform AI-powered research into viral content across 6+ channels—**100% automation, zero manual work**_

[Documentation](#-documentation) • [Quick Start](#-quick-start) • [Architecture](#-architecture) • [API Setup](#-prerequisites--api-setup) • [Contributing](#-contributing)

</div>

---

## 📋 Overview

**Autonomous AI Marketing Orchestrator** is a production-grade, open-source workflow automation system that leverages LangChain multi-agent AI to autonomously generate, repurpose, and distribute marketing content across all major channels—from research reports to viral social media videos.

### 🎯 What It Does

- **🤖 Multi-Agent Orchestration**: Master AI agent (powered by Gemini/GPT-4) dynamically routes tasks to specialized sub-agents
- **📊 Autonomous Research**: Deep-dive market intelligence & topic analysis from multiple sources
- **📝 Newsletter Generation**: High-conversion, SEO-optimized long-form content in minutes
- **𝕏 Social Repurposing**: Automatic conversion to viral Twitter threads, TikTok scripts, YouTube Shorts
- **🎬 AI Avatar Video**: Generate photorealistic talking head videos with **400+ neural TTS voices** (Microsoft Edge-TTS) — **zero licensing costs**
- **🎨 Visual Asset Generation**: AI-powered image generation with prompt refinement (DALL-E 3, Gemini, Imagen)
- **📧 Email Distribution**: Formatted HTML email templates with tracking integration

### 💡 Why This Exists

Most marketing automation tools cost $49–$299/month **per user**. This system:
- ✅ **100% free infrastructure** (leveraging open-source n8n, free APIs)
- ✅ **Self-hosted** (full data control, no vendor lock-in)
- ✅ **Enterprise-grade** (production-tested, scalable)
- ✅ **Extensible** (add custom tools/models easily)

---

## 🏗️ Architecture

### Agent Workflow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                  Marketing Team AI Agent                         │
│                   (LangChain + Gemini 2.5)                       │
│                   Master Orchestrator                            │
└────────────────────────────┬────────────────────────────────────┘
                             │
                ┌────────────┼────────────┐
                │            │            │
       ┌────────▼────────┐   │   ┌────────▼────────┐
       │ Email Research  │   │   │  Newsletter     │
       │ Report Tool     │   │   │  Generation     │
       │ (Deep Dive)     │   │   │  Tool           │
       └─────────────────┘   │   └────────┬────────┘
                             │            │
                             │    ┌───────▼────────┐
                             │    │  Content       │
                             │    │  Repurposing   │
                             │    │  Router        │
                             │    └───┬────┬───┬───┘
                             │        │    │   │
                    ┌────────┴────┬───┘    │   └──────────────┐
                    │             │        │                  │
           ┌────────▼──────┐  ┌───▼──────┬────────┐  ┌────────▼──┐
           │  Twitter      │  │ TikTok/  │ Image  │  │   Slack   │
           │  Thread Tool  │  │ Reels    │ Gen    │  │  Webhook  │
           │               │  │ Script   │ Tool   │  │  Notif    │
           └────────────────┘  └──┬───┬──┴────────┘  └───────────┘
                                  │   │
                         ┌────────▼───▼────────┐
                         │ Talking Avatar      │
                         │ Generation Tool     │
                         │ (Python + Edge-TTS) │
                         └─────────────────────┘
```

### Component Architecture

```
n8n Workflow Execution Environment
│
├── Master Agent: marketing_team_agent.json
│   └─ Memory Management (Conversation History)
│   └─ Task Routing Logic
│   └─ Tool Selection & Execution
│
├── Tool Workflows (6 Sub-Agents)
│   ├─ email_research_report_tool.json     → Perplexity/Brave API
│   ├─ write_newsletter_tool.json          → Gemini/GPT-4
│   ├─ repurpose_to_twitter_thread_tool    → Content LLM
│   ├─ repurpose_to_short_form_script      → TikTok/Reels Optimizer
│   ├─ generate_image_tool.json            → DALL-E 3 / Imagen
│   └─ generate_talking_avatar_tool.json   → Python subprocess
│
└── Python Helper Layer
    ├─ generate_avatar.py                  → Edge-TTS + Gradio
    └─ requirements.txt                    → Dependencies
```

---

## 🔧 Features & Tools

### 1. **Email Research Report Tool**
- **Purpose**: Autonomous deep-dive research on any topic
- **Uses**: Perplexity AI, Brave Search API, Web scraping
- **Output**: Structured markdown research reports with citations
- **Use Cases**: Market analysis, competitor intelligence, trend research

### 2. **Newsletter Generation Tool**
- **Purpose**: Create SEO-optimized, high-conversion long-form newsletters
- **Uses**: Gemini 2.5 Pro (or GPT-4) with custom prompt engineering
- **Output**: HTML + Markdown newsletter templates
- **Features**: 
  - Automatic headline A/B variants
  - CTA optimization
  - Readability scoring
  - SEO meta tags

### 3. **Twitter Thread Repurposing Tool**
- **Purpose**: Convert any content into viral multi-tweet threads
- **Uses**: LLM with thread-specific prompt templates
- **Output**: JSON-formatted tweet sequence with optimal timing
- **Features**:
  - Hook optimization
  - Engagement prediction
  - Hashtag suggestions
  - Thread continuity scoring

### 4. **Short-Form Script Generator**
- **Purpose**: Write production-ready 60-second video scripts
- **Target Platforms**: TikTok, Instagram Reels, YouTube Shorts
- **Uses**: Platform-specific prompt engineering
- **Output**: Scene-by-scene script breakdown with timing
- **Features**:
  - Hook lines for first 3 seconds
  - Pacing suggestions
  - B-roll cues
  - Call-to-action templates

### 5. **AI Image Generation Tool**
- **Purpose**: Generate on-brand marketing visuals & thumbnails
- **Models**: DALL-E 3 (primary), Google Imagen (fallback)
- **Pipeline**: Prompt refinement → Generation → Style consistency
- **Output**: High-res PNG/JPEG with metadata
- **Use Cases**: Blog thumbnails, social cards, product mockups

### 6. **Talking Avatar Video Generator**
- **Purpose**: Create photorealistic AI video avatars speaking your script
- **Stack**:
  - **Text-to-Speech**: Microsoft Edge-TTS (400+ voices, zero cost)
  - **Lip-Sync**: Hugging Face Gradio API (EchoMimic/SadTalker deep learning models)
  - **Video Encoding**: FFmpeg
- **Output**: MP4 video with realistic facial animation
- **Cost**: **$0/month** (vs. HeyGen @ $29–$299/mo)
- **Quality**: Production-grade, no watermarks

### 7. **Master Orchestrator Agent**
- **Purpose**: Intelligent workflow routing & decision-making
- **Powers**: LangChain ReAct agent pattern with Gemini 2.5 Pro
- **Features**:
  - Conversational memory (multi-turn dialogue)
  - Dynamic tool selection
  - Error recovery & retries
  - Quality scoring & validation
  - Slack webhook notifications

---

## 📋 Prerequisites & API Setup

### Required API Keys

| Service | Purpose | Cost | Setup Link |
|---------|---------|------|------------|
| **Google Cloud (Gemini)** | Master Agent & LLM | Free tier (60 req/min) | [Create Project](https://console.cloud.google.com) |
| **OpenAI (GPT-4 / DALL-E 3)** | Fallback LLM & Image Gen | $0.03–$0.30/req | [API Keys](https://platform.openai.com/api-keys) |
| **Perplexity AI** | Research & Web Search | Free tier (5 req/day) | [API Docs](https://docs.perplexity.ai) |
| **Slack Webhooks** | Notifications | Free | [App Setup](https://api.slack.com/apps) |

### System Requirements

- **n8n**: v1.0+ (self-hosted or cloud)
- **Python**: 3.10+
- **RAM**: 4GB minimum (8GB recommended)
- **Storage**: 2GB for avatars/images
- **Network**: Stable internet, port 5678 for n8n UI

### Installation Prerequisites

```bash
# System dependencies (Ubuntu/Debian)
sudo apt-get update
sudo apt-get install python3.10 python3-pip ffmpeg

# Python dependencies
python -m pip install --upgrade pip
pip install edge-tts gradio_client websockets pydantic requests
```

**Docker Setup** (Recommended):
```bash
docker run -d \
  -p 5678:5678 \
  -e DB_TYPE=postgres \
  -e DB_POSTGRESDB_HOST=postgres \
  -v n8n_data:/home/node/.n8n \
  n8nio/n8n:latest

# Inside container, install Python helpers:
docker exec -it n8n_container python -m pip install edge-tts gradio_client websockets
```

---

## ⚡ Quick Start

### Step 1: Clone Repository

```bash
git clone https://github.com/muaazx/autonomous-ai-marketing-orchestrator.git
cd autonomous-ai-marketing-orchestrator
```

### Step 2: Configure Environment Variables

Create a `.env` file in the project root:

```env
# Google Cloud / Gemini
GOOGLE_API_KEY=your_google_api_key_here
GOOGLE_PROJECT_ID=your-project-id

# OpenAI
OPENAI_API_KEY=sk-xxxxxxxxxxxx

# Perplexity (Research)
PERPLEXITY_API_KEY=pplx-xxxxxxxxxxxx

# Slack Notifications
SLACK_WEBHOOK_URL=https://hooks.slack.com/services/YOUR/WEBHOOK/URL

# n8n Configuration
N8N_HOST=0.0.0.0
N8N_PORT=5678
N8N_SECURE_COOKIE=false
N8N_PROTOCOL=http
```

**🔐 Security Best Practice**: Never commit `.env` to version control. Add to `.gitignore`:
```
.env
*.local
node_modules/
.n8n/
```

### Step 3: Import Workflows into n8n

1. **Launch n8n**: Navigate to `http://localhost:5678`
2. **Import Tool Workflows First** (in this order):
   - `email_research_report_tool.json`
   - `write_newsletter_tool.json`
   - `repurpose_to_twitter_thread_tool.json`
   - `repurpose_to_short_form_script_tool.json`
   - `generate_image_tool.json`
   - `generate_talking_avatar_tool.json`
3. **Then Import Master Agent**: `marketing_team_agent.json`

**Import Steps**:
```
Workflows → Import from File → Select .json → Confirm → Activate
```

### Step 4: Configure n8n Credentials

In n8n Credentials tab, add:

| Credential Type | Details |
|-----------------|---------|
| **Google API** | API Key + Project ID |
| **OpenAI API** | API Secret Key |
| **Webhook** | Slack incoming webhook URL |
| **HTTP** | Basic auth if needed for Perplexity |

### Step 5: Set Up Python Avatar Helper

```bash
# Copy avatar helper to n8n server
cp generate_avatar.py /path/to/n8n/installation/

# Test avatar generation
python generate_avatar.py "Hello! Welcome to the Autonomous AI Marketing Orchestrator."
```

Expected output: `output_avatar.mp4` (10–30 seconds depending on text length)

### Step 6: Test End-to-End Workflow

1. In n8n, open `marketing_team_agent.json`
2. Click **Test Workflow**
3. Provide sample input:
   ```json
   {
     "topic": "The Future of AI in 2025",
     "goal": "Create a newsletter + Twitter thread + TikTok script"
   }
   ```
4. Monitor execution and check Slack notifications

---

## ⚙️ Configuration & Customization

### Master Agent System Prompt

Edit `marketing_team_agent.json` → **Gemini Setup Node** → Adjust:

```
You are a world-class marketing orchestrator AI. Your role is to:
1. Analyze the user's request
2. Break down complex tasks into sub-goals
3. Route tasks to specialized marketing tools
4. Synthesize results into cohesive campaigns
5. Provide strategic recommendations

TOOLS AT YOUR DISPOSAL:
- email_research_report: Deep market research
- write_newsletter: Newsletter generation
- twitter_thread: Social repurposing
- short_form_script: Video script generation
- image_gen: Visual asset creation
- talking_avatar: AI video generation

Always prioritize data accuracy, brand consistency, and audience engagement.
```

### Scheduling & Automation Triggers

**Daily Newsletter Generation** (Cron):
```json
{
  "trigger": "Cron",
  "cron": "0 6 * * *",
  "timezone": "UTC",
  "payload": {
    "topic": "Daily AI News Recap",
    "auto_publish": true
  }
}
```

**Webhook Triggers** (Real-time):
```
POST http://your-n8n-instance.com/webhook/marketing-agent
Content-Type: application/json

{
  "content": "Your content here",
  "channels": ["email", "twitter", "tiktok"],
  "priority": "high"
}
```

### Output Formats & Template Customization

**Newsletter Template Variables**:
```handlebars
{{topic}}
{{date}}
{{key_insights}}  → Auto-populated from research
{{call_to_action}}
{{social_links}}
```

**Twitter Thread Variables**:
```handlebars
{{hook_tweet}}
{{thread_body}}
{{engagement_metrics}}
{{call_to_action_tweet}}
```

### Custom Tool Development

Add a new tool workflow:

1. Create `my_custom_tool.json`
2. Add to master agent's tool list:
   ```json
   {
     "tool_name": "my_custom_tool",
     "workflow_id": "uuid",
     "description": "What this tool does"
   }
   ```
3. Reference in agent prompt
4. Test in isolation before integrating

### Performance Tuning

| Parameter | Recommendation |
|-----------|-----------------|
| **Max Tokens (LLM)** | 2000 for research, 1500 for social |
| **Temperature** | 0.7 (creative), 0.3 (factual) |
| **Retry Count** | 3 (with exponential backoff) |
| **Timeout** | 120s for avatars, 30s for text gen |
| **Concurrency** | 2 (to avoid rate limiting) |

---

## 🧪 Testing & Validation

### Unit Testing Individual Tools

```bash
# Test avatar generation
python generate_avatar.py "Test message" --output test_avatar.mp4 --voice "en-US-AriaNeural"

# Verify n8n workflow syntax
curl -X GET http://localhost:5678/api/v1/workflows?filter=marketing_team_agent
```

### Integration Testing

Create a test file `test_workflow.json`:
```json
{
  "topic": "AI Trends in Marketing",
  "goal": "Full multi-channel campaign",
  "expected_outputs": ["newsletter", "twitter_thread", "tiktok_script", "avatar_video"]
}
```

Execute and validate outputs match schema.

### Monitoring & Alerts

Enable logging in n8n:
```bash
N8N_LOG_LEVEL=debug npm start
```

Monitor:
- API rate limiting (Gemini: 60/min, OpenAI: varies)
- Avatar generation queue (max 5 concurrent)
- Storage usage (avatars: ~50MB each)

---

## 📚 Documentation

- **Workflow Docs**: See [`WORKFLOWS.md`](WORKFLOWS.md) for detailed tool specifications
- **API Reference**: [`API.md`](API.md) documents all webhook payloads and response formats
- **Troubleshooting**: [`TROUBLESHOOTING.md`](TROUBLESHOOTING.md) for common issues
- **Deployment**: [`DEPLOYMENT.md`](DEPLOYMENT.md) for production setup

---

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. **Fork** this repository
2. **Create a branch**: `git checkout -b feature/my-new-tool`
3. **Make changes** and test thoroughly
4. **Submit a PR** with a clear description

### Contribution Guidelines

- Follow existing code style (PEP 8 for Python, JSON formatting for workflows)
- Add tests for new tools
- Update documentation
- Reference any related issues

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for details.

---

## 📈 Roadmap

- [ ] **v1.1**: Multi-language support (Spanish, French, German)
- [ ] **v1.2**: LinkedIn post auto-generation
- [ ] **v1.3**: Analytics dashboard (content performance tracking)
- [ ] **v1.4**: A/B testing framework for copy variants
- [ ] **v2.0**: Fine-tuned model training pipeline
- [ ] **v2.1**: Real-time YouTube Live integration

---

## 📄 License

This project is licensed under the **MIT License** — see [`LICENSE`](LICENSE) for details.

**TL;DR**: You're free to use, modify, and distribute this code for personal and commercial purposes.

---

## 🙋 Support & Community

- **Issues**: [GitHub Issues](https://github.com/muaazx/autonomous-ai-marketing-orchestrator/issues)
- **Discussions**: [GitHub Discussions](https://github.com/muaazx/autonomous-ai-marketing-orchestrator/discussions)
- **Email**: [contact@yourcompany.com](mailto:contact@yourcompany.com)

---

## 🎓 Credits & Acknowledgments

- **n8n** — Open-source workflow automation
- **LangChain** — AI agent orchestration framework
- **Google Cloud (Gemini)** — Advanced LLM capabilities
- **OpenAI (GPT-4, DALL-E)** — Superior language and vision models
- **Microsoft Edge-TTS** — Production-grade text-to-speech
- **Hugging Face** — Open-source deep learning models

---

<div align="center">

**[⬆ Back to Top](#-autonomous-ai-marketing-orchestrator)**

Made with ❤️ by the community

![GitHub Stars](https://img.shields.io/github/stars/muaazx/autonomous-ai-marketing-orchestrator?style=social)
![GitHub Forks](https://img.shields.io/github/forks/muaazx/autonomous-ai-marketing-orchestrator?style=social)

</div>
