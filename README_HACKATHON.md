# Confluence AI Content Intelligence 🤖

> **AI-Powered Content Health Analysis for Confluence Cloud**

[![Atlassian Forge](https://img.shields.io/badge/Atlassian-Forge-0052CC?logo=atlassian)](https://developer.atlassian.com/platform/forge/)
[![GitHub Models](https://img.shields.io/badge/AI-GitHub_Models-181717?logo=github)](https://github.com/marketplace/models)
[![Codegeist 2025](https://img.shields.io/badge/Hackathon-Codegeist_2025-orange)](https://codegeist.devpost.com/)

**🏆 Codegeist 2025 Hackathon Entry** - Category: Best Rovo Apps

---

## 📖 **What Does It Do?**

Confluence AI Content Intelligence automatically analyzes your Confluence pages for:
- **Content Quality** - Identifies outdated, incomplete, or low-quality documentation
- **Broken Links** - Detects and suggests fixes for broken internal/external links
- **Smart Recommendations** - Provides actionable improvement suggestions

All powered by **Rovo Agents** (Atlassian's AI agent system) + **GitHub Models** (free LLM API).

---

## ✨ **Key Features**

### **1. Content Health Analyzer Agent** 🔍
- Analyzes page quality (0-100 health score)
- Detects outdated temporal references ("Q1 2024", "last quarter")
- Checks structural quality (headings, lists, images)
- Identifies missing or incomplete sections

### **2. Link Fixer Agent** 🔗
- Scans all links (internal, external, Jira)
- Checks HTTP status codes (404, 500, etc.)
- Suggests automatic repairs with confidence scores
- One-click fix for high-confidence repairs

### **3. Action Recommender Agent** 💡
- Generates prioritized improvement recommendations
- Estimates effort (minutes) and impact (0-100)
- Context-aware suggestions based on page type
- Tracks completion and effectiveness

### **4. Health Dashboard** 📊
- Real-time content health overview
- Visual breakdown (quality, freshness, structure, links)
- Issue list with quick-fix buttons
- Trend tracking (improving/declining/stable)

---

## 🎥 **Demo**

[Watch Demo Video](link-to-video) | [Try Live Demo](link-to-demo)

### Screenshots:

**Dashboard View:**
![Dashboard](docs/screenshots/dashboard.png)

**Content Analyzer in Action:**
![Analyzer](docs/screenshots/analyzer.png)

**Link Fixer:**
![Link Fixer](docs/screenshots/link-fixer.png)

---

## 🏗️ **Architecture**

```
┌─────────────────────────────────────────┐
│         Confluence Cloud                 │
│  (User interacts with pages/spaces)     │
└────────────────┬────────────────────────┘
                 │
                 ↓
┌─────────────────────────────────────────┐
│       Atlassian Forge Platform          │
│                                          │
│  ┌────────────────────────────────────┐ │
│  │   3 Rovo Agents                    │ │
│  │   ├── Content Analyzer             │ │
│  │   ├── Link Fixer                   │ │
│  │   └── Action Recommender           │ │
│  └────────────────────────────────────┘ │
│                                          │
│  ┌────────────────────────────────────┐ │
│  │   Dashboard UI (Forge UI Kit)      │ │
│  │   └── Embedded in Confluence       │ │
│  └────────────────────────────────────┘ │
└────────────────┬────────────────────────┘
                 │
                 ↓
┌─────────────────────────────────────────┐
│    GitHub Models API (FREE)             │
│    ├── gpt-4o-mini (primary)            │
│    ├── gpt-4o (complex analysis)        │
│    └── phi-4-mini-instruct (simple)     │
└─────────────────────────────────────────┘
```

**Why This Tech Stack?**
- **Forge**: Serverless, no infrastructure management
- **Rovo Agents**: Native Confluence AI integration
- **GitHub Models**: Free LLM API with GPT-4o access
- **No backend needed**: Everything runs on Forge platform

---

## 🚀 **Installation**

### **Prerequisites**
- Node.js 18+ or 20+
- Forge CLI: `npm install -g @forge/cli`
- Atlassian account (free tier works!)
- GitHub account (for Models API access)

### **Step 1: Clone and Install**

```bash
git clone https://github.com/YOUR_USERNAME/confluence-ai-hackathon.git
cd confluence-ai-hackathon/forge-app
npm install
```

### **Step 2: Set Up Environment**

```bash
# Copy environment template
cp .env.example .env

# Edit .env and add your GitHub token
# Get token from: https://github.com/settings/tokens
GITHUB_TOKEN=your_github_token_here
```

### **Step 3: Deploy to Forge**

```bash
# Login to Forge CLI
forge login

# Deploy the app
forge deploy

# Install to your Confluence site
forge install
```

### **Step 4: Test the Agents**

1. Go to any Confluence page
2. Click "Apps" in top navigation
3. Find "Confluence AI" agents
4. Try "Analyze this page" or "Check links"

---

## 🧪 **Testing Locally**

```bash
# Run in development mode
forge tunnel

# This creates a tunnel to your local machine
# Changes appear instantly in Confluence
```

---

## 💻 **Tech Details**

### **Built With:**
- **Platform**: Atlassian Forge
- **Agents**: Rovo (rovo:agent, rovo:action modules)
- **LLM**: GitHub Models API
  - Primary: gpt-4o-mini (fast, efficient)
  - Complex tasks: gpt-4o (high accuracy)
  - Fallback: phi-4-mini-instruct (ultra-fast)
- **UI**: Forge UI Kit 2.0 (React-based)
- **Language**: JavaScript/TypeScript

### **Why GitHub Models?**
- ✅ **100% FREE** (no API costs)
- ✅ Access to GPT-4o and GPT-4o-mini
- ✅ No credit card required
- ✅ Easy migration to Azure OpenAI later

### **Code Quality:**
- ESLint configured
- TypeScript for type safety
- Comprehensive error handling
- Structured logging

---

## 📊 **Performance**

- **Analysis Time**: 2-5 seconds per page
- **Link Checking**: 1-3 seconds per 10 links
- **Dashboard Load**: < 1 second
- **Cost**: $0 (GitHub Models is free!)

---

## 🎯 **Roadmap**

### **Hackathon MVP (✅ Complete)**
- [x] 3 Rovo agents
- [x] Dashboard UI
- [x] GitHub Models integration
- [x] Basic recommendations

### **Post-Hackathon (Future)**
- [ ] Semantic content analysis (ML embeddings)
- [ ] Predictive content decay alerts
- [ ] Multi-language support
- [ ] Slack/Teams notifications
- [ ] Enterprise features (SSO, audit logs)

---

## 🤝 **Contributing**

This is a hackathon project, but contributions are welcome!

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 **License**

MIT License - see [LICENSE](LICENSE) file for details

---

## 👤 **Author**

**Ricardo Miranda**  
- Email: programming.artificial@gmwllc.net
- Company: GMW LLC
- Hackathon: Atlassian Codegeist 2025

---

## 🙏 **Acknowledgments**

- **Atlassian** - For the amazing Forge platform and Rovo Agents
- **GitHub** - For free access to GPT-4o via Models API
- **Codegeist 2025** - For the motivation to build this!

---

## 📞 **Support**

- **Issues**: [GitHub Issues](https://github.com/YOUR_USERNAME/confluence-ai-hackathon/issues)
- **Documentation**: See `docs/` folder
- **Demo**: [Watch Video](link-to-video)

---

**Built with ❤️ for Atlassian Codegeist 2025**
