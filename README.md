# Confluence AI Content Intelligence

**AI-Powered Content Health Analysis for Confluence Cloud**

[![Atlassian Forge](https://img.shields.io/badge/Atlassian-Forge-0052CC?logo=atlassian)](https://developer.atlassian.com/platform/forge/)
[![GitHub Models](https://img.shields.io/badge/AI-GitHub_Models-181717?logo=github)](https://github.com/marketplace/models)
[![Status](https://img.shields.io/badge/Status-In_Development-yellow)]()

---

## 📚 **Documentation Index**

### **Active Development Plan**
👉 **[DUAL_TRACK_DEVELOPMENT_PLAN.md](./DUAL_TRACK_DEVELOPMENT_PLAN.md)** ← **START HERE**
- **36-day timeline** (Hackathon + Production tracks)
- **Shared architecture** for code reuse
- **Day-by-day breakdown** with checkpoints
- **Current authoritative plan**

### **Development Guides** ✨ NEW
- 🎨 **[FRONTEND_DEVELOPMENT_GUIDE.md](./FRONTEND_DEVELOPMENT_GUIDE.md)** - Complete Forge + Rovo agents development
  - Forge app structure and manifest.yml
  - All 3 Rovo agents (Content Analyzer, Link Fixer, Action Recommender)
  - Dashboard UI components (HealthScore, IssueList)
  - Testing, deployment, and troubleshooting
  
- ⚙️ **[BACKEND_DEVELOPMENT_GUIDE.md](./BACKEND_DEVELOPMENT_GUIDE.md)** - Complete Shared-Core + Python agents development
  - Modular Monolith architecture
  - LLM Router (GitHub Models integration)
  - Shared-Core modules (Content Analysis, Link Detection, Recommendations)
  - Production Python agents with ML features
  - FastAPI backend and observability setup

- 📖 **[PROCESS_GUIDE.md](./PROCESS_GUIDE.md)** - Comprehensive methodology and workflow patterns
  - Business foundation and system architecture
  - Development phases and decision-making framework
  - Complete end-to-end process documentation

### **Reference Documents**
- **[AI_AGENT_DEVELOPMENT_PLAN.md](./AI_AGENT_DEVELOPMENT_PLAN.md)** - Python agent architecture details
- **[docs/Confluence_AI_Content_Intelligence_Business_Plan.md](./docs/Confluence_AI_Content_Intelligence_Business_Plan.md)** - Business strategy and market analysis
- **[docs/TECHNICAL_SPECIFICATION_FOR_AI_AGENTS.md](./docs/TECHNICAL_SPECIFICATION_FOR_AI_AGENTS.md)** - Technical architecture
- **[docs/POST_MVP_COMPLETE_SPECIFICATION.md](./docs/POST_MVP_COMPLETE_SPECIFICATION.md)** - Post-launch features

### **Deprecated Documents** (Historical Reference)
- ~~STEP_BY_STEP_GUIDE.md~~ - Superseded by dual-track plan
- ~~DEVELOPMENT_PLAN.md~~ - Old rule-based approach
- ~~QUICK_START_GUIDE.md~~ - Old 4-hour quick start

---

## 🎯 **Project Overview**

### **What We're Building**
An AI-powered Confluence app that automatically analyzes content health and provides intelligent recommendations.

### **Two Versions (Built in Parallel)**

#### **🏆 Hackathon Version (Days 1-18)**
- **Goal:** Win $2,000 "Best Rovo Apps" prize
- **Architecture:** Forge + Rovo Agents
- **LLM:** GitHub Models (FREE)
- **Features:**
  - Content Health Analyzer agent
  - Link Fixer agent
  - Action Recommender agent
  - Basic dashboard

#### **💰 Production Version (Days 1-36)**
- **Goal:** Commercial SaaS ($99-299/month)
- **Architecture:** Forge + Rovo + Advanced Python Agents
- **LLM:** GitHub Models → Azure OpenAI (scalable)
- **Features:**
  - All hackathon features
  - Semantic content analysis
  - ML-based link repair
  - Predictive recommendations
  - Enterprise features

---

## 🏗️ **Architecture**

```
📦 Project Structure
├── forge-app/              # Forge app with Rovo agents (Hackathon)
├── shared-core/            # Shared business logic (used by both!)
├── ai-agents/              # Advanced Python agents (Production)
└── docs/                   # Business and technical documentation
```

**Key Principle:** 80% of code is shared between both versions!

---

## 🚀 **Current Status**

**Date:** November 16, 2025  
**Timeline:** 36 days total

### **Completed** ✅
- [x] Business planning and market research
- [x] Technical architecture design
- [x] Development plan created
- [x] Prerequisites verified (Node.js, Python, Forge CLI)
- [x] Atlassian accounts setup
- [x] GitHub Models access configured
- [x] Python environment created

### **In Progress** 🔄
- [ ] Install Python dependencies
- [ ] Create shared-core modules
- [ ] Build Rovo agents (hackathon track)
- [ ] Build Python agents (production track)

### **Next Milestone**
**Day 5:** Hackathon MVP functional

---

## 💻 **Tech Stack**

### **Hackathon Track**
- **Platform:** Atlassian Forge
- **Agents:** Rovo (rovo:agent, rovo:action)
- **LLM:** GitHub Models (gpt-4o-mini, gpt-4o)
- **Language:** JavaScript/TypeScript
- **UI:** Forge UI Kit 2.0

### **Production Track**
- **Platform:** Forge + Python Backend
- **Agents:** Microsoft Agent Framework
- **LLM:** GitHub Models → Azure OpenAI
- **Backend:** FastAPI
- **Observability:** OpenTelemetry + AI Toolkit
- **Language:** Python 3.12 + TypeScript

---

## 📈 **Success Metrics**

### **Hackathon (Day 18)**
- [ ] 3 Rovo agents implemented
- [ ] Working demo in Confluence
- [ ] Hackathon submission complete
- [ ] **Target:** Win $2,000 prize

### **Production (Day 36)**
- [ ] Advanced Python agent system
- [ ] Enterprise features complete
- [ ] Documentation and deployment ready
- [ ] **Target:** Launch beta, acquire 10 customers

---

## 🔗 **Links**

- **Hackathon:** [Atlassian Codegeist](https://codegeist.devpost.com/)
- **Forge Docs:** [developer.atlassian.com](https://developer.atlassian.com/platform/forge/)
- **GitHub Models:** [github.com/marketplace/models](https://github.com/marketplace/models)
- **Confluence Instance:** [gmwllc0320.atlassian.net](https://gmwllc0320.atlassian.net)

---

## 👤 **Developer**

Ricardo Miranda  
Email: programming.artificial@gmwllc.net  
Company: GMW LLC

---

## 📄 **License**

Proprietary - All Rights Reserved  
© 2025 GMW LLC

---

**Ready to build?** → See [DUAL_TRACK_DEVELOPMENT_PLAN.md](./DUAL_TRACK_DEVELOPMENT_PLAN.md) for next steps!
