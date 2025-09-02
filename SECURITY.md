# 🔒 Security Guidelines

## 🚨 **IMPORTANT: Never Commit API Keys or Secrets**

This document outlines security best practices for the LLM Response Evaluator project.

## ✅ **What Was Fixed**

GitHub's push protection detected an OpenAI API key in the repository and blocked the push. We have:
- ✅ Removed the API key from git history
- ✅ Updated .gitignore to prevent future accidents
- ✅ Successfully pushed the cleaned repository

## 🛡️ **Security Best Practices**

### **1. Environment Variables**
- ✅ **DO**: Use environment variables for API keys
- ❌ **DON'T**: Hardcode API keys in source code
- ❌ **DON'T**: Commit `.env` files to git

### **2. Proper API Key Handling**

**✅ Correct Way:**
```bash
# Set environment variable
export OPENAI_API_KEY="your_api_key_here"

# Or use .env file (NOT committed to git)
echo "OPENAI_API_KEY=your_api_key_here" > .env
```

**❌ Wrong Way:**
```python
# Never do this!
openai_key = "sk-your-actual-api-key-here"
```

### **3. .gitignore Configuration**
Our `.gitignore` includes:
```gitignore
.env
*/.env
*.log
__pycache__/
```

### **4. Docker Security**
When using Docker, pass secrets as environment variables:
```bash
# ✅ Correct
docker run -e OPENAI_API_KEY="your_key" llm-evaluator

# ❌ Wrong - don't build secrets into images
```

## 🔧 **How to Use API Keys Safely**

### **Local Development:**
1. Copy the template:
   ```bash
   cp env_template.txt .env
   ```
2. Edit `.env` with your actual API key
3. The `.env` file is already in `.gitignore`

### **Docker Deployment:**
```bash
# Method 1: Command line
docker run -e OPENAI_API_KEY="your_key" llm-evaluator

# Method 2: Environment file (not committed)
echo "OPENAI_API_KEY=your_key" > docker.env
docker run --env-file docker.env llm-evaluator
```

### **Production Deployment:**
- Use container orchestration secrets (Kubernetes secrets, Docker secrets)
- Use cloud provider secret management (AWS Secrets Manager, Azure Key Vault)
- Use environment variable injection in CI/CD pipelines

## 🚨 **If You Accidentally Commit a Secret**

### **Immediate Steps:**
1. **Rotate the API key immediately** at https://platform.openai.com/api-keys
2. **Remove from git history** (we've done this)
3. **Force push the cleaned history**
4. **Update all deployments** with the new key

### **Git History Cleanup (Done):**
```bash
# Remove sensitive files from history
git filter-branch --force --index-filter 'git rm --cached --ignore-unmatch .env backend/.env' --prune-empty --tag-name-filter cat -- --all

# Force push cleaned history
git push --force-with-lease origin main

# Clean up local repository
rm -rf .git/refs/original/
git reflog expire --expire=now --all
git gc --prune=now --aggressive
```

## 🔍 **Security Checklist**

Before committing, always check:
- [ ] No API keys in source code
- [ ] No `.env` files being committed
- [ ] No hardcoded passwords or tokens
- [ ] Sensitive data is in `.gitignore`
- [ ] Use `git status` to review what you're committing

## 📚 **Additional Resources**

- [GitHub Secret Scanning](https://docs.github.com/en/code-security/secret-scanning)
- [OpenAI API Key Best Practices](https://platform.openai.com/docs/guides/safety-best-practices)
- [Git Filter-Branch Documentation](https://git-scm.com/docs/git-filter-branch)

## 🎯 **Remember**

> **"The best security practice is prevention"**

Always double-check what you're committing, and use environment variables for all sensitive data!
