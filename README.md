# 🚀 The Recap AI — Marketing Team Agent (100% Free SaaS Stack)

Welcome to **The Recap AI Marketing Team Agent** workspace. This repository contains the complete n8n workflow ecosystem, sub-tool workflows, and the **100% free, automated talking avatar generation stack** (replacing paid services like HeyGen with Microsoft Edge-TTS and Hugging Face Gradio API).

---

## 🏗️ Architecture & Component Overview

The Marketing Team Agent consists of a primary AI Orchestrator Agent and 6 specialized sub-tool workflows:

| Workflow File | Type | Description |
| --- | --- | --- |
| [`marketing_team_agent.json`](file:///d:/n8n%20AUTOMATIONS/Marketing%20Team%20Agent/marketing_team_agent.json) | **Main Agent** | LangChain AI Agent powered by Gemini 2.5 Pro with memory and strategic thinking. |
| [`write_newsletter_tool.json`](file:///d:/n8n%20AUTOMATIONS/Marketing%20Team%20Agent/write_newsletter_tool.json) | **Tool** | Generates daily AI news recap newsletters using Gemini 2.5 Pro. |
| [`repurpose_to_twitter_thread_tool.json`](file:///d:/n8n%20AUTOMATIONS/Marketing%20Team%20Agent/repurpose_to_twitter_thread_tool.json) | **Tool** | Converts newsletter content into multi-tweet Twitter (X) threads. |
| [`repurpose_to_short_form_script_tool.json`](file:///d:/n8n%20AUTOMATIONS/Marketing%20Team%20Agent/repurpose_to_short_form_script_tool.json) | **Tool** | Writes 60-second TikTok / Shorts / Reels video scripts with visual hints. |
| [`generate_talking_avatar_tool.json`](file:///d:/n8n%20AUTOMATIONS/Marketing%20Team%20Agent/generate_talking_avatar_tool.json) | **Tool** | Executes local Python script to render talking avatar video using Edge-TTS + Hugging Face. |
| [`generate_image_tool.json`](file:///d:/n8n%20AUTOMATIONS/Marketing%20Team%20Agent/generate_image_tool.json) | **Tool** | Refines prompts using Gemini and generates brand visuals using DALL-E 3. |
| [`email_research_report_tool.json`](file:///d:/n8n%20AUTOMATIONS/Marketing%20Team%20Agent/email_research_report_tool.json) | **Tool** | Compiles deep research reports into modern HTML email templates and sends via email. |

---

## 🎭 100% Free Talking Avatar Stack (`generate_avatar.py`)

Instead of paying $29–$299/mo for HeyGen, this project uses:
1. **Microsoft Edge-TTS**: 400+ ultra-realistic neural TTS voices (`en-US-AriaNeural`, `en-US-GuyNeural`, `en-GB-SoniaNeural`, etc.) with zero fees and no rate limits.
2. **Hugging Face Gradio API**: Animates static avatar image ([`avatar.jpg`](file:///d:/n8n%20AUTOMATIONS/Marketing%20Team%20Agent/avatar.jpg)) using audio-driven deep learning models (EchoMimic / SadTalker) with automatic multi-space failovers.

### Python Prerequisites

Install the lightweight Python dependencies on the server running your n8n instance:

```bash
python -m pip install edge-tts gradio_client websockets
```

*(If using Docker, run `docker exec -it <n8n_container> python -m pip install edge-tts gradio_client websockets`)*

### Testing locally

Run a test avatar generation from CLI:

```bash
python generate_avatar.py "Hello! Welcome to The Recap AI Marketing Team Agent."
```

---

## 📥 How to Import into n8n

1. Open your n8n dashboard.
2. Click **Workflows** -> **Import from File**.
3. Import all 6 tool workflows first:
   - `write_newsletter_tool.json`
   - `repurpose_to_twitter_thread_tool.json`
   - `repurpose_to_short_form_script_tool.json`
   - `generate_talking_avatar_tool.json`
   - `generate_image_tool.json`
   - `email_research_report_tool.json`
4. Import `marketing_team_agent.json`.
5. Ensure credentials for Google Gemini (PaLM / Gemini API), Perplexity (for deep research), and Slack webhooks are configured.

---

## ⚙️ Configuration & Environment Variables

- **Slack Webhooks**: Update `"YOUR_SLACK_WEBHOOK_URL_HERE"` in tool workflows with your Slack incoming webhook URL.
- **Avatar Image**: Place your custom speaker photo as `avatar.jpg` in the script directory.
