# GitHub Repository Strategy

## 📦 **Two Separate Repositories**

### **1. Hackathon Repository (PUBLIC)** 🏆

**Repository Name:** `confluence-ai-hackathon`  
**Visibility:** PUBLIC (required for Codegeist judging)  
**Purpose:** Win $2,000 "Best Rovo Apps" prize

#### **What Goes Here:**
```
confluence-ai-hackathon/
├── forge-app/                    # Complete Forge app
│   ├── manifest.yml              # Rovo agent configuration
│   ├── src/
│   │   ├── rovo-agents/          # 3 Rovo agents
│   │   ├── dashboard/            # Dashboard UI
│   │   └── utils/
│   ├── static/
│   ├── package.json
│   └── .gitignore
│
├── docs/                         # Public documentation
│   ├── README.md                 # Main project description
│   ├── ARCHITECTURE.md           # System architecture
│   ├── DEMO.md                   # Demo instructions
│   └── screenshots/              # Demo screenshots
│
├── .env.example                  # Template (NO secrets)
├── .gitignore                    # Comprehensive ignore file
├── LICENSE                       # MIT or similar open license
└── README.md                     # Hackathon-focused README
```

#### **What MUST be Excluded:**
- ❌ Real `.env` file
- ❌ GitHub personal access tokens
- ❌ Confluence API tokens
- ❌ Production code (Python agents, FastAPI)
- ❌ Customer data
- ❌ Business plans with revenue details

#### **README Focus:**
- Hackathon submission (Codegeist judges will see this)
- "How to install and test" instructions
- Demo video/screenshots
- Technical architecture (Forge + Rovo + GitHub Models)
- Open source contribution welcome

---

### **2. Production Repository (PRIVATE)** 💰

**Repository Name:** `confluence-ai-production`  
**Visibility:** PRIVATE (commercial SaaS code)  
**Purpose:** Commercial product ($99-299/month)

#### **What Goes Here:**
```
confluence-ai-production/
├── forge-app/                    # Forge app (same as hackathon)
│   └── (identical to hackathon repo)
│
├── shared-core/                  # Business logic (PRIVATE)
│   ├── __init__.py
│   ├── llm_router.py             # LLM abstraction
│   ├── content_analysis/         # Quality analyzer
│   ├── link_detection/           # Link health checker
│   ├── recommendations/          # Recommendations engine
│   └── utils/
│
├── ai-agents/                    # Production Python agents (PRIVATE)
│   ├── agents/
│   │   ├── advanced_content_analyzer.py
│   │   ├── semantic_link_fixer.py
│   │   └── predictive_recommender.py
│   ├── api/
│   │   └── fastapi_server.py     # REST API
│   ├── tracing/                  # Observability
│   ├── tests/                    # Test suite
│   ├── requirements.txt
│   ├── .env.example              # Template
│   └── .gitignore
│
├── docs/                         # Business documentation (PRIVATE)
│   ├── BUSINESS_PLAN.md          # Revenue model, pricing
│   ├── TECHNICAL_SPEC.md         # Complete tech spec
│   ├── DEPLOYMENT.md             # Production deployment
│   └── CUSTOMER_ONBOARDING.md    # Customer setup guide
│
├── scripts/                      # Deployment scripts
│   ├── deploy_azure.sh
│   └── backup_db.sh
│
├── .github/
│   └── workflows/                # CI/CD pipelines
│       ├── test.yml
│       └── deploy.yml
│
├── .env.example                  # Template (NO secrets)
├── .gitignore                    # Comprehensive ignore file
├── LICENSE                       # Proprietary license
└── README.md                     # Production-focused README
```

#### **What MUST be Excluded:**
- ❌ Real `.env` file
- ❌ API keys and tokens
- ❌ Customer data
- ❌ Database dumps
- ❌ Actual revenue numbers

#### **README Focus:**
- Setup instructions for team
- Architecture (full system)
- Development workflow
- Deployment procedures
- "Commercial SaaS" branding

---

## 🔄 **Code Sharing Strategy**

### **Shared Code (80% overlap):**
The `forge-app/` directory is **identical** in both repos. We maintain them separately for:
1. **Public demo** (hackathon) - judges see working code
2. **Commercial protection** (production) - business logic stays private

### **Sync Approach:**
```bash
# Option 1: Manual sync (recommended for hackathon)
# Copy forge-app/ from production to hackathon when stable

# Option 2: Git subtree (advanced)
# Link forge-app/ as subtree between repos
```

---

## 🚀 **GitHub Repository Creation Commands**

### **Step 1: Create Repositories on GitHub.com**

**For Hackathon (PUBLIC):**
1. Go to https://github.com/new
2. Repository name: `confluence-ai-hackathon`
3. Description: "AI-powered Confluence content health analyzer (Codegeist 2025 Hackathon Entry)"
4. Visibility: **Public**
5. Initialize: **Do NOT** check "Add README" (we have one)
6. Click "Create repository"

**For Production (PRIVATE):**
1. Go to https://github.com/new
2. Repository name: `confluence-ai-production`
3. Description: "Confluence AI Content Intelligence - Commercial SaaS (Private)"
4. Visibility: **Private**
5. Initialize: **Do NOT** check "Add README"
6. Click "Create repository"

### **Step 2: Initialize Local Repos**

```powershell
# Navigate to project root
cd "E:\02_Projects\01_Project GMW\20-Atlassian_AI\Confluent_Ai_Search"

# Initialize Git (if not already done)
git init
git add .gitignore
git commit -m "Initial commit: Add .gitignore for security"
```

### **Step 3: Prepare Hackathon Repo (PUBLIC)**

```powershell
# Create hackathon branch
git checkout -b hackathon-public

# Remove private files for hackathon
Remove-Item -Recurse -Force shared-core/
Remove-Item -Recurse -Force ai-agents/
Remove-Item docs/Confluence_AI_Content_Intelligence_Business_Plan.md

# Verify no secrets
git status
# Should only see: forge-app/, docs/ (public), .gitignore, README.md

# Commit
git add .
git commit -m "Hackathon submission: Forge app with 3 Rovo agents"

# Push to GitHub (replace <username> with your GitHub username)
git remote add hackathon https://github.com/<username>/confluence-ai-hackathon.git
git push -u hackathon hackathon-public:main
```

### **Step 4: Prepare Production Repo (PRIVATE)**

```powershell
# Switch back to main branch
git checkout main

# Ensure all files present
git add .
git commit -m "Production: Complete dual-track system"

# Push to GitHub (replace <username> with your GitHub username)
git remote add production https://github.com/<username>/confluence-ai-production.git
git push -u production main
```

---

## 📋 **Pre-Push Checklist**

### **Before pushing to Hackathon (PUBLIC):**
- [ ] `.env` file NOT in repo
- [ ] No API keys in code
- [ ] No customer data
- [ ] Only `forge-app/` and public docs
- [ ] README emphasizes hackathon entry
- [ ] LICENSE is open (MIT/Apache)

### **Before pushing to Production (PRIVATE):**
- [ ] `.env` file NOT in repo
- [ ] No API keys in code
- [ ] No customer data
- [ ] All components present (forge-app, shared-core, ai-agents)
- [ ] README emphasizes commercial SaaS
- [ ] LICENSE is proprietary

---

## 🎯 **Next Actions**

**I'll prepare ready-to-run commands for you in the next step.**

You'll need to:
1. Create 2 repos on GitHub.com (I'll give exact settings)
2. Run the PowerShell commands I provide
3. Verify both repos are clean (no secrets)
4. Continue development

Ready?
