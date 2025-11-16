# 🔐 Security Guide: What NOT to Commit

## ❌ **NEVER Commit These Files**

### **1. Environment Variables**
- ❌ `.env` - Contains all your secrets
- ❌ Any file with "token", "key", "secret", "password" in the name
- ❌ Configuration files with real credentials

### **2. API Keys and Tokens**
- ❌ `GITHUB_TOKEN` - Your personal access token
- ❌ `CONFLUENCE_API_TOKEN` - Confluence authentication
- ❌ `AZURE_OPENAI_KEY` - Azure credentials (if migrating)
- ❌ Any JWT secrets or API keys

### **3. Customer Data**
- ❌ Confluence page content (customer data)
- ❌ User information
- ❌ Analytics data
- ❌ Any CSV/Excel files with real data

### **4. Virtual Environments**
- ❌ `venv/` directory (can be recreated with requirements.txt)
- ❌ `node_modules/` directory (can be recreated with package.json)

### **5. IDE Configuration (Personal Settings)**
- ❌ `.vscode/` folder (except shared settings)
- ❌ `.idea/` folder (JetBrains IDEs)
- ❌ Personal editor configs

---

## ✅ **Safe to Commit**

### **1. Templates and Examples**
- ✅ `.env.example` - Template with placeholders
- ✅ `README.md` - Documentation
- ✅ Configuration templates

### **2. Source Code**
- ✅ `.py` files (Python source code)
- ✅ `.js`, `.ts` files (JavaScript/TypeScript)
- ✅ `.jsx`, `.tsx` files (React components)

### **3. Dependency Lists**
- ✅ `requirements.txt` (Python dependencies)
- ✅ `package.json` (Node.js dependencies)
- ✅ `manifest.yml` (Forge configuration - no secrets)

### **4. Documentation**
- ✅ All `.md` files
- ✅ Architecture diagrams
- ✅ Development guides

---

## 🛡️ **Security Best Practices**

### **Before Your First Commit:**

1. **Check `.gitignore` is in place:**
   ```bash
   cat .gitignore | grep -i "env\|token\|secret\|key"
   ```

2. **Verify `.env` is NOT tracked:**
   ```bash
   git status
   # Should NOT see .env in the list
   ```

3. **Use `.env.example` instead:**
   ```bash
   # Copy template (one-time setup)
   cp .env.example .env
   
   # Fill in your real values in .env
   # Commit .env.example (safe template)
   ```

4. **Check for secrets before commit:**
   ```bash
   git diff --cached | grep -i "token\|key\|secret\|password"
   # Should return nothing
   ```

---

## 🚨 **What to Do if You Accidentally Commit a Secret**

### **IMMEDIATELY:**

1. **Rotate the compromised credential:**
   - GitHub Token: https://github.com/settings/tokens → Delete old token
   - Confluence API Token: https://id.atlassian.com/manage-profile/security/api-tokens → Revoke

2. **Remove from Git history:**
   ```bash
   # Remove file from Git history (dangerous - use carefully)
   git filter-branch --force --index-filter \
     "git rm --cached --ignore-unmatch path/to/file" \
     --prune-empty --tag-name-filter cat -- --all
   
   # Force push (WARNING: rewrites history)
   git push origin --force --all
   ```

3. **Generate new credentials:**
   - Create new GitHub token
   - Create new Confluence API token
   - Update `.env` file locally

---

## 📋 **Pre-Commit Checklist**

Before every `git commit`, verify:

- [ ] `.env` file is NOT in `git status`
- [ ] No API keys visible in code (use environment variables)
- [ ] No customer data in files
- [ ] `.gitignore` is present and comprehensive
- [ ] Only `.env.example` committed (not `.env`)

---

## 🔍 **Tools to Help**

### **1. git-secrets (AWS tool)**
Prevents you from committing secrets:
```bash
# Install
brew install git-secrets  # macOS
choco install git-secrets  # Windows

# Setup for repo
git secrets --install
git secrets --register-aws
```

### **2. Pre-commit Hooks**
Automatic checks before commit:
```bash
# Install pre-commit
pip install pre-commit

# Create .pre-commit-config.yaml (we can generate this)
pre-commit install
```

---

## 💡 **Remember**

> **"Once a secret is committed to Git, consider it compromised forever."**

Even if you delete it in the next commit, it's still in Git history. Always rotate compromised credentials immediately.

---

## 📞 **Emergency Contact**

If you accidentally commit a secret to the **public hackathon repo**:

1. **Stop immediately** - Don't push to GitHub yet
2. **Rotate the credential** - Generate new tokens
3. **Clean Git history** - Use commands above
4. **Verify clean** - Check with `git log --all --full-history -- "*.env"`

---

**Questions?** See Ricardo Miranda (programming.artificial@gmwllc.net)
