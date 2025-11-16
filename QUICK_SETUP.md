# 🚀 Quick Start: Create GitHub Repos

## ✅ Security Verified
- `.env` properly ignored
- No tokens in tracked files
- `.gitignore` comprehensive
- **SAFE TO PROCEED!**

---

## 📋 **Execute These Steps**

### **STEP 1: Create Repos on GitHub.com** (5 minutes)

#### **Hackathon Repo (PUBLIC)**
1. Open: https://github.com/new
2. Settings:
   - Name: `confluence-ai-hackathon`
   - Description: `AI-powered Confluence content analyzer - Codegeist 2025`
   - Visibility: **PUBLIC** ☑️
   - **Uncheck** all "Initialize" options
3. Click "Create repository"
4. **Leave the tab open** (you'll need the URL)

#### **Production Repo (PRIVATE)**
1. Open new tab: https://github.com/new
2. Settings:
   - Name: `confluence-ai-production`  
   - Description: `Confluence AI - Commercial SaaS (Private)`
   - Visibility: **PRIVATE** ☑️
   - **Uncheck** all "Initialize" options
3. Click "Create repository"
4. **Leave the tab open**

---

### **STEP 2: Get Your GitHub Username**

```powershell
# Find your GitHub username
# Look at either repo URL - it's the part after github.com/
# Example: https://github.com/ricardomiranda/confluence-ai-production
# Username is: ricardomiranda
```

**Your GitHub username:** `________________` (write it down!)

---

### **STEP 3: Run PowerShell Commands** (2 minutes)

**Copy this entire block and run it:**

```powershell
# Set your GitHub username (CHANGE THIS!)
$GITHUB_USER = "YOUR_GITHUB_USERNAME_HERE"

# Navigate to project
cd "E:\02_Projects\01_Project GMW\20-Atlassian_AI\Confluent_Ai_Search"

# Add all files
git add .

# Show what will be committed
Write-Host "`n=== FILES TO COMMIT ===" -ForegroundColor Cyan
git status --short | Select-Object -First 30

# VERIFY: No .env, no venv/, no tokens
Write-Host "`n⚠️  VERIFY ABOVE: Should NOT see .env or venv/" -ForegroundColor Yellow
Write-Host "Press Enter if looks good, Ctrl+C to abort..." -ForegroundColor Yellow
Read-Host

# Commit everything
git commit -m "Initial commit: Confluence AI dual-track system"

# Add production remote
git remote add origin "https://github.com/$GITHUB_USER/confluence-ai-production.git"

# Push to production (PRIVATE)
git branch -M main
git push -u origin main

Write-Host "`n✅ Production repo complete!" -ForegroundColor Green
```

---

### **STEP 4: Create Hackathon Branch** (2 minutes)

**Run this block:**

```powershell
# Create public-safe branch
git checkout -b hackathon-public

# Use hackathon README
Copy-Item README_HACKATHON.md README.md -Force

# Remove PRIVATE components
git rm -r --cached shared-core/
git rm -r --cached ai-agents/agents/ -ErrorAction SilentlyContinue
git rm -r --cached ai-agents/api/ -ErrorAction SilentlyContinue
git rm -r --cached ai-agents/tracing/ -ErrorAction SilentlyContinue
git rm --cached ai-agents/.env -ErrorAction SilentlyContinue
git rm --cached docs/Confluence_AI_Content_Intelligence_Business_Plan.md -ErrorAction SilentlyContinue
git rm --cached BACKEND_DEVELOPMENT_GUIDE.md -ErrorAction SilentlyContinue
git rm --cached PROCESS_GUIDE.md -ErrorAction SilentlyContinue

# Stage changes
git add -A

# Show what will be in PUBLIC repo
Write-Host "`n=== PUBLIC REPO CONTENTS ===" -ForegroundColor Cyan
git ls-files | Select-Object -First 30

Write-Host "`n⚠️  VERIFY: Should only see forge-app/, docs/, README" -ForegroundColor Yellow
Write-Host "Press Enter if looks good, Ctrl+C to abort..." -ForegroundColor Yellow
Read-Host

# Commit public version
git commit -m "Hackathon entry: Forge app with 3 Rovo agents (PUBLIC)"

# Add hackathon remote
git remote add hackathon "https://github.com/$GITHUB_USER/confluence-ai-hackathon.git"

# Push to hackathon (PUBLIC)
git push -u hackathon hackathon-public:main

Write-Host "`n✅ Hackathon repo complete!" -ForegroundColor Green
```

---

### **STEP 5: Return to Main** (10 seconds)

```powershell
# Switch back to full codebase
git checkout main

# Verify you're on main
git branch
# Should show: * main

Write-Host "`n✅ ALL DONE! Both repos created successfully!" -ForegroundColor Green
```

---

## 🎯 **Verification**

Visit your repos:
- **Production:** https://github.com/YOUR_USERNAME/confluence-ai-production
- **Hackathon:** https://github.com/YOUR_USERNAME/confluence-ai-hackathon

**Hackathon should show:**
- ✅ forge-app/ directory
- ✅ README.md (hackathon-focused)
- ✅ .gitignore, SECURITY.md
- ❌ NO shared-core/
- ❌ NO ai-agents/
- ❌ NO .env files

**Production should show:**
- ✅ Everything (complete codebase)
- ✅ Private visibility

---

## 🚨 **If Something Goes Wrong**

**Token accidentally pushed?**
1. **STOP** immediately
2. Go to https://github.com/settings/tokens
3. **Delete the exposed token**
4. Generate new token
5. Update ai-agents/.env locally
6. Contact me for history cleanup

---

## 📞 **Ready to Execute?**

1. Read through all steps first
2. Have GitHub.com open
3. Have PowerShell ready
4. Replace `YOUR_GITHUB_USERNAME_HERE` in Step 3
5. Run each block carefully
6. Verify at checkpoints

**Questions before starting? Let me know!**
