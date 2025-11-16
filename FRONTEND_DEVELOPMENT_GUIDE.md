# Frontend Development Guide
## Confluence AI Content Intelligence - Hackathon Track (Forge + Rovo)

**Created:** November 16, 2025  
**Purpose:** Complete guide for frontend/Forge development (Rovo agents + Dashboard UI)  
**Technology Stack:** Atlassian Forge, Rovo Agents, JavaScript/TypeScript, Forge UI Kit 2.0  
**Timeline:** Days 1-18 (Hackathon track completion)

---

## 📋 **Table of Contents**

1. [Frontend Overview](#frontend-overview)
2. [Environment Setup](#environment-setup)
3. [Forge App Structure](#forge-app-structure)
4. [Rovo Agents Development](#rovo-agents-development)
5. [Dashboard UI Development](#dashboard-ui-development)
6. [Confluence Integration](#confluence-integration)
7. [Testing Frontend Components](#testing-frontend-components)
8. [Deployment](#deployment)
9. [Troubleshooting](#troubleshooting)

---

## 🎨 **Frontend Overview**

### **What Is the Frontend?**

The **Frontend** in this project consists of:

1. **Atlassian Forge App** (Serverless platform hosting everything)
2. **3 Rovo Agents** (AI agents that call shared-core Python logic)
3. **Dashboard UI** (Forge UI Kit 2.0 - React-based components embedded in Confluence)

### **Frontend Architecture Diagram**

```
┌─────────────────────────────────────────────────────────────────┐
│                      CONFLUENCE CLOUD                            │
│  User's Confluence instance (gmwllc0320.atlassian.net)         │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ↓ (Webhooks, user actions)
┌─────────────────────────────────────────────────────────────────┐
│                    ATLASSIAN FORGE PLATFORM                      │
│                    (Frontend Layer - THIS GUIDE)                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              ROVO AGENTS (JavaScript/TypeScript)         │  │
│  │  ┌────────────────────────────────────────────────────┐  │  │
│  │  │  Agent 1: Content Analyzer                         │  │  │
│  │  │  - Receives page analysis requests                 │  │  │
│  │  │  - Calls shared-core Python modules                │  │  │
│  │  │  - Returns quality scores (0-100)                  │  │  │
│  │  └────────────────────────────────────────────────────┘  │  │
│  │  ┌────────────────────────────────────────────────────┐  │  │
│  │  │  Agent 2: Link Fixer                               │  │  │
│  │  │  - Detects broken links                            │  │  │
│  │  │  - Calls shared-core for link health checks        │  │  │
│  │  │  - Suggests/applies repairs                        │  │  │
│  │  └────────────────────────────────────────────────────┘  │  │
│  │  ┌────────────────────────────────────────────────────┐  │  │
│  │  │  Agent 3: Action Recommender                       │  │  │
│  │  │  - Generates recommendations                       │  │  │
│  │  │  - Calls shared-core for prioritization           │  │  │
│  │  │  - Returns actionable steps                        │  │  │
│  │  └────────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │         DASHBOARD UI (Forge UI Kit 2.0)                  │  │
│  │  ┌────────────────────────────────────────────────────┐  │  │
│  │  │  Health Score Widget                               │  │  │
│  │  │  - Overall space health: 0-100                     │  │  │
│  │  │  - Color-coded: Green (80+), Yellow (50-79), Red   │  │  │
│  │  │  - Trend visualization (improving/declining)       │  │  │
│  │  └────────────────────────────────────────────────────┘  │  │
│  │  ┌────────────────────────────────────────────────────┐  │  │
│  │  │  Issue List Component                              │  │  │
│  │  │  - Shows broken links                              │  │  │
│  │  │  - Shows outdated pages                            │  │  │
│  │  │  - Priority sorting (high/medium/low)              │  │  │
│  │  │  - One-click fix buttons                           │  │  │
│  │  └────────────────────────────────────────────────────┘  │  │
│  │  ┌────────────────────────────────────────────────────┐  │  │
│  │  │  Recommendations Panel                             │  │  │
│  │  │  - AI-generated action items                       │  │  │
│  │  │  - Effort estimates (minutes)                      │  │  │
│  │  │  - Impact scores                                   │  │  │
│  │  └────────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────┬───────────────────────────────────────┘
                          │
                          ↓ (Calls shared-core via HTTP or direct import)
┌─────────────────────────────────────────────────────────────────┐
│                    SHARED-CORE MODULES                           │
│              (Python Modular Monolith - Backend logic)          │
│  - llm_router.py                                                │
│  - content_analysis/analyzer.py                                 │
│  - link_detection/detector.py                                   │
│  - recommendations/engine.py                                    │
└─────────────────────────────────────────────────────────────────┘
```

### **Key Frontend Responsibilities**

| Component | Responsibility | Technology |
|-----------|----------------|------------|
| **Rovo Agents** | Handle AI requests, call shared-core, return results | JavaScript/TypeScript |
| **Dashboard UI** | Display health metrics, issue lists, recommendations | Forge UI Kit 2.0 (React) |
| **Forge Platform** | Host everything, handle webhooks, storage, auth | Atlassian Forge |

### **Frontend vs Backend Split**

| Layer | What It Does | Where It Lives |
|-------|--------------|----------------|
| **Frontend** | User interface, Rovo agents, Confluence integration | `forge-app/` (THIS GUIDE) |
| **Backend** | Business logic, LLM calls, analysis algorithms | `shared-core/`, `ai-agents/` (See BACKEND_DEVELOPMENT_GUIDE.md) |

---

## 🔧 **Environment Setup**

### **Prerequisites** ✅ COMPLETE

Before starting frontend development, ensure:

1. **Node.js installed:**
   ```powershell
   node --version  # Should show v18.x or v20.x
   ```

2. **Forge CLI installed:**
   ```powershell
   forge --version  # Should show v5.x or later
   ```

3. **Forge CLI authenticated:**
   ```powershell
   forge login
   # Already authenticated as: Ricardo Miranda (programming.artificial@gmwllc.net)
   ```

4. **Confluence test instance:**
   - URL: https://gmwllc0320.atlassian.net
   - Test Space: "Tes Space"

### **Create Forge App** ⏳ PENDING

**When:** Day 2-3  
**What to Do:**

1. **Initialize Forge App:**
   ```powershell
   cd "e:\02_Projects\01_Project GMW\20-Atlassian_AI\Confluent_Ai_Search"
   forge create
   ```

2. **When prompted, choose:**
   - App name: `confluence-ai-content-intelligence`
   - Category: `Confluence app`
   - Template: `Confluence app with custom UI (Forge UI Kit 2.0)`

3. **Result:**
   ```
   forge-app/
   ├── manifest.yml          # App configuration
   ├── package.json          # Node.js dependencies
   ├── src/
   │   ├── index.jsx         # Entry point
   │   └── ...
   ```

### **Install Frontend Dependencies** ⏳ PENDING

**When:** Day 2  
**What to Do:**

```powershell
cd forge-app
npm install @forge/ui @forge/api @microsoft/agent-framework
npm install axios dotenv
```

**Dependencies Explained:**
- `@forge/ui` - Forge UI Kit components (buttons, cards, etc.)
- `@forge/api` - Confluence REST API wrapper
- `@microsoft/agent-framework` - Rovo agent support
- `axios` - HTTP client for calling shared-core
- `dotenv` - Environment variable management

---

## 📁 **Forge App Structure**

### **Complete Directory Structure**

```
📦 forge-app/
│
├── manifest.yml                     # Forge app configuration (MOST IMPORTANT)
├── package.json                     # Node.js dependencies
├── .env                             # Environment variables (GitHub token, etc.)
│
├── 📁 src/
│   ├── index.jsx                    # Main entry point
│   │
│   ├── 📁 rovo-agents/
│   │   ├── content-analyzer-agent.js       # Rovo Agent 1
│   │   ├── link-fixer-agent.js             # Rovo Agent 2
│   │   └── action-recommender-agent.js     # Rovo Agent 3
│   │
│   ├── 📁 dashboard/
│   │   ├── index.jsx                # Main dashboard
│   │   ├── health-score.jsx         # Health visualization widget
│   │   ├── issue-list.jsx           # Issues display component
│   │   └── recommendations.jsx      # Recommendations panel
│   │
│   ├── 📁 utils/
│   │   ├── api-client.js            # Calls shared-core modules
│   │   ├── confluence-client.js     # Confluence API wrapper
│   │   └── format-helpers.js        # Data formatting utilities
│   │
│   └── 📁 config/
│       └── constants.js             # App constants
│
├── 📁 static/
│   ├── assets/
│   │   ├── logo.png                 # App logo
│   │   └── icons/                   # UI icons
│   └── styles/
│       └── custom.css               # Custom CSS (if needed)
│
└── 📁 tests/
    ├── rovo-agents.test.js          # Rovo agent tests
    └── dashboard.test.js            # UI component tests
```

### **manifest.yml - The Heart of Forge Apps**

**File:** `forge-app/manifest.yml`

**Purpose:** Defines app configuration, modules, permissions, Rovo agents

**Complete Configuration:**

```yaml
modules:
  # Rovo Agents (Required for hackathon prize)
  rovo:agent:
    - key: content-analyzer-agent
      name: Content Analyzer
      function: contentAnalyzerAgent
      description: Analyzes Confluence page quality using AI
      
    - key: link-fixer-agent
      name: Link Fixer
      function: linkFixerAgent
      description: Detects and repairs broken links automatically
      
    - key: action-recommender-agent
      name: Action Recommender
      function: actionRecommenderAgent
      description: Generates prioritized recommendations for content health

  # Dashboard UI (Embedded in Confluence)
  confluence:spacePage:
    - key: content-intelligence-dashboard
      resource: main
      title: Content Intelligence Dashboard
      
  # Webhooks (Trigger agents automatically)
  webhook:
    - key: page-updated-webhook
      path: /page-updated
      function: handlePageUpdated

# Resources
resources:
  - key: main
    path: src/index.jsx

# Permissions (What app can access)
permissions:
  scopes:
    - read:confluence-content.all
    - write:confluence-content
    - read:confluence-space.summary
    - storage:app

# App metadata
app:
  id: ari:cloud:ecosystem::app/YOUR_APP_ID
  name: Confluence AI Content Intelligence
  description: AI-powered content health monitoring for Confluence
```

**Key Sections Explained:**

| Section | Purpose | Critical For |
|---------|---------|--------------|
| `modules.rovo:agent` | Define Rovo agents | Hackathon prize eligibility ✅ |
| `modules.confluence:spacePage` | Add dashboard to Confluence | User interface ✅ |
| `modules.webhook` | Auto-trigger agents | Real-time monitoring |
| `permissions.scopes` | Access Confluence data | Required for analysis |

---

## 🤖 **Rovo Agents Development**

### **What Are Rovo Agents?**

**Rovo Agents** are Atlassian's AI agent system:
- Define agents in `manifest.yml` (`rovo:agent` modules)
- Each agent is a JavaScript function
- Agents call shared-core Python modules for business logic
- Required for hackathon "Best Rovo Apps" prize eligibility

### **Agent 1: Content Analyzer**

**File:** `forge-app/src/rovo-agents/content-analyzer-agent.js`

**Purpose:** Analyze page quality (0-100 score), detect issues, generate insights

**Complete Implementation:**

```javascript
import api, { route } from "@forge/api";
import axios from "axios";

/**
 * Content Analyzer Rovo Agent
 * 
 * Called when: User opens page, scheduled scan runs
 * Does: Analyzes page quality using shared-core logic
 * Returns: Quality score (0-100), issues list, recommendations
 */
export async function contentAnalyzerAgent(context) {
    console.log("🔍 Content Analyzer Agent triggered", context);
    
    try {
        // 1. Extract page information from context
        const { pageId, spaceKey } = context;
        
        // 2. Fetch Confluence page content
        const pageContent = await fetchPageContent(pageId);
        
        // 3. Call shared-core Python module for analysis
        const analysis = await callSharedCore("content_analysis/analyzer", {
            content: pageContent.body,
            metadata: {
                title: pageContent.title,
                lastModified: pageContent.version.when,
                author: pageContent.version.by.displayName,
                labels: pageContent.metadata.labels
            }
        });
        
        // 4. Format results for Rovo response
        return {
            type: "success",
            data: {
                qualityScore: analysis.quality_score,
                issues: analysis.issues,
                recommendations: analysis.recommendations,
                timestamp: new Date().toISOString()
            },
            message: `Page health: ${getHealthLabel(analysis.quality_score)}`
        };
        
    } catch (error) {
        console.error("❌ Content Analyzer error:", error);
        return {
            type: "error",
            message: "Failed to analyze page content",
            error: error.message
        };
    }
}

/**
 * Fetch Confluence page content via Forge API
 */
async function fetchPageContent(pageId) {
    const response = await api.asUser().requestConfluence(
        route`/rest/api/content/${pageId}?expand=body.storage,version,metadata.labels`
    );
    
    if (!response.ok) {
        throw new Error(`Failed to fetch page: ${response.status}`);
    }
    
    return await response.json();
}

/**
 * Call shared-core Python module
 * (Assumes shared-core is exposed as HTTP endpoint or Lambda)
 */
async function callSharedCore(module, data) {
    const SHARED_CORE_URL = process.env.SHARED_CORE_URL || "http://localhost:8000";
    
    const response = await axios.post(`${SHARED_CORE_URL}/${module}`, data);
    return response.data;
}

/**
 * Get health label from score
 */
function getHealthLabel(score) {
    if (score >= 80) return "Excellent ✅";
    if (score >= 50) return "Good ⚠️";
    return "Needs Attention ❌";
}
```

**Key Points:**
- ✅ Uses Confluence API to fetch page content
- ✅ Calls shared-core Python module (no logic duplication)
- ✅ Returns structured results Rovo can display
- ✅ Handles errors gracefully

---

### **Agent 2: Link Fixer**

**File:** `forge-app/src/rovo-agents/link-fixer-agent.js`

**Purpose:** Detect broken links, suggest repairs, apply fixes automatically

**Complete Implementation:**

```javascript
import api, { route } from "@forge/api";
import axios from "axios";

/**
 * Link Fixer Rovo Agent
 * 
 * Called when: User requests link check, scheduled scan runs
 * Does: Detects broken links, suggests/applies repairs
 * Returns: Broken links list, repair suggestions, fix status
 */
export async function linkFixerAgent(context) {
    console.log("🔗 Link Fixer Agent triggered", context);
    
    try {
        const { pageId, autoFix = false } = context;
        
        // 1. Fetch page content
        const pageContent = await fetchPageContent(pageId);
        
        // 2. Call shared-core for link detection
        const linkAnalysis = await callSharedCore("link_detection/detector", {
            content: pageContent.body.storage.value,
            pageId: pageId,
            spaceKey: pageContent.space.key
        });
        
        // 3. If autoFix enabled, apply repairs
        let fixResults = null;
        if (autoFix && linkAnalysis.broken_links.length > 0) {
            fixResults = await applyLinkFixes(pageId, linkAnalysis.repair_suggestions);
        }
        
        // 4. Return results
        return {
            type: "success",
            data: {
                totalLinks: linkAnalysis.total_links,
                brokenLinks: linkAnalysis.broken_links,
                repairSuggestions: linkAnalysis.repair_suggestions,
                fixesApplied: fixResults
            },
            message: `Found ${linkAnalysis.broken_links.length} broken links` +
                     (fixResults ? `, fixed ${fixResults.fixed_count}` : "")
        };
        
    } catch (error) {
        console.error("❌ Link Fixer error:", error);
        return {
            type: "error",
            message: "Failed to check links",
            error: error.message
        };
    }
}

/**
 * Apply link fixes to Confluence page
 */
async function applyLinkFixes(pageId, repairSuggestions) {
    const fixes = [];
    
    for (const suggestion of repairSuggestions) {
        if (suggestion.confidence > 0.8) {  // Only auto-fix high-confidence repairs
            try {
                // Update page content with fixed link
                await updatePageLink(pageId, suggestion.oldUrl, suggestion.newUrl);
                fixes.push({ url: suggestion.oldUrl, status: "fixed" });
            } catch (error) {
                fixes.push({ url: suggestion.oldUrl, status: "failed", error: error.message });
            }
        }
    }
    
    return {
        fixed_count: fixes.filter(f => f.status === "fixed").length,
        fixes: fixes
    };
}

/**
 * Update link in Confluence page
 */
async function updatePageLink(pageId, oldUrl, newUrl) {
    // 1. Fetch current page content
    const page = await fetchPageContent(pageId);
    
    // 2. Replace old link with new link
    const updatedContent = page.body.storage.value.replace(
        new RegExp(oldUrl, 'g'),
        newUrl
    );
    
    // 3. Update page via Confluence API
    await api.asUser().requestConfluence(
        route`/rest/api/content/${pageId}`,
        {
            method: "PUT",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                version: { number: page.version.number + 1 },
                title: page.title,
                type: "page",
                body: {
                    storage: {
                        value: updatedContent,
                        representation: "storage"
                    }
                }
            })
        }
    );
}

async function fetchPageContent(pageId) {
    const response = await api.asUser().requestConfluence(
        route`/rest/api/content/${pageId}?expand=body.storage,version,space`
    );
    return await response.json();
}

async function callSharedCore(module, data) {
    const SHARED_CORE_URL = process.env.SHARED_CORE_URL || "http://localhost:8000";
    const response = await axios.post(`${SHARED_CORE_URL}/${module}`, data);
    return response.data;
}
```

**Key Features:**
- ✅ Detects all link types (internal, external, Jira, etc.)
- ✅ Auto-fixes high-confidence repairs (confidence > 80%)
- ✅ Suggests manual review for low-confidence cases
- ✅ Updates Confluence pages via API

---

### **Agent 3: Action Recommender**

**File:** `forge-app/src/rovo-agents/action-recommender-agent.js`

**Purpose:** Generate prioritized recommendations for improving content health

**Complete Implementation:**

```javascript
import api, { route } from "@forge/api";
import axios from "axios";

/**
 * Action Recommender Rovo Agent
 * 
 * Called when: User requests recommendations, dashboard loads
 * Does: Generates prioritized action items using shared-core
 * Returns: Recommendations with priority, effort, impact scores
 */
export async function actionRecommenderAgent(context) {
    console.log("💡 Action Recommender Agent triggered", context);
    
    try {
        const { spaceKey, pageId } = context;
        
        // 1. Fetch space or page data
        const targetData = pageId 
            ? await fetchPageContent(pageId)
            : await fetchSpacePages(spaceKey);
        
        // 2. Call shared-core recommendations engine
        const recommendations = await callSharedCore("recommendations/engine", {
            target: pageId ? "page" : "space",
            data: targetData,
            context: {
                spaceKey: spaceKey,
                userId: context.userId
            }
        });
        
        // 3. Format recommendations by priority
        const sortedRecommendations = recommendations.actions.sort(
            (a, b) => b.priority_score - a.priority_score
        );
        
        // 4. Return results
        return {
            type: "success",
            data: {
                recommendations: sortedRecommendations.map(rec => ({
                    title: rec.title,
                    description: rec.description,
                    priority: rec.priority,  // "high", "medium", "low"
                    effort: rec.effort_minutes,
                    impact: rec.impact_score,  // 0-100
                    actions: rec.actions  // Array of executable actions
                })),
                totalActions: sortedRecommendations.length,
                highPriority: sortedRecommendations.filter(r => r.priority === "high").length
            },
            message: `Generated ${sortedRecommendations.length} recommendations`
        };
        
    } catch (error) {
        console.error("❌ Action Recommender error:", error);
        return {
            type: "error",
            message: "Failed to generate recommendations",
            error: error.message
        };
    }
}

/**
 * Fetch all pages in a space
 */
async function fetchSpacePages(spaceKey) {
    const response = await api.asUser().requestConfluence(
        route`/rest/api/content?spaceKey=${spaceKey}&type=page&expand=version,metadata.labels&limit=100`
    );
    return await response.json();
}

async function fetchPageContent(pageId) {
    const response = await api.asUser().requestConfluence(
        route`/rest/api/content/${pageId}?expand=body.storage,version,metadata.labels`
    );
    return await response.json();
}

async function callSharedCore(module, data) {
    const SHARED_CORE_URL = process.env.SHARED_CORE_URL || "http://localhost:8000";
    const response = await axios.post(`${SHARED_CORE_URL}/${module}`, data);
    return response.data;
}
```

**Key Features:**
- ✅ Works at page or space level
- ✅ Priority-based sorting (high/medium/low)
- ✅ Effort estimation (time to complete in minutes)
- ✅ Impact scoring (0-100, how much improvement expected)

---

## 🎨 **Dashboard UI Development**

### **Dashboard Overview**

**Location:** Embedded in Confluence space page  
**Technology:** Forge UI Kit 2.0 (React-based components)  
**Purpose:** Visual interface showing health metrics, issues, recommendations

### **Main Dashboard Component**

**File:** `forge-app/src/dashboard/index.jsx`

**Purpose:** Main dashboard container that orchestrates all widgets

**Complete Implementation:**

```jsx
import React, { useState, useEffect } from "react";
import ForgeReconciler, { Text, Button, Fragment } from "@forge/react";
import { invoke } from "@forge/bridge";

import HealthScore from "./health-score";
import IssueList from "./issue-list";
import Recommendations from "./recommendations";

/**
 * Main Dashboard Component
 * 
 * Displays:
 * - Overall space health score
 * - List of issues (broken links, outdated content)
 * - Prioritized recommendations
 */
const Dashboard = () => {
    const [loading, setLoading] = useState(true);
    const [dashboardData, setDashboardData] = useState(null);
    const [error, setError] = useState(null);
    
    useEffect(() => {
        loadDashboardData();
    }, []);
    
    /**
     * Load dashboard data from Rovo agents
     */
    const loadDashboardData = async () => {
        try {
            setLoading(true);
            
            // Call all 3 Rovo agents in parallel
            const [contentAnalysis, linkAnalysis, recommendations] = await Promise.all([
                invoke("contentAnalyzerAgent", { spaceKey: context.extension.space.key }),
                invoke("linkFixerAgent", { spaceKey: context.extension.space.key }),
                invoke("actionRecommenderAgent", { spaceKey: context.extension.space.key })
            ]);
            
            setDashboardData({
                health: contentAnalysis.data,
                links: linkAnalysis.data,
                recommendations: recommendations.data
            });
            
            setLoading(false);
        } catch (err) {
            console.error("Failed to load dashboard:", err);
            setError(err.message);
            setLoading(false);
        }
    };
    
    /**
     * Refresh dashboard data
     */
    const handleRefresh = () => {
        loadDashboardData();
    };
    
    if (loading) {
        return <Text>Loading Content Intelligence Dashboard...</Text>;
    }
    
    if (error) {
        return (
            <Fragment>
                <Text>Error loading dashboard: {error}</Text>
                <Button text="Retry" onClick={handleRefresh} />
            </Fragment>
        );
    }
    
    return (
        <Fragment>
            <Text content="# 🤖 Content Intelligence Dashboard" />
            <Text content="AI-powered insights for your Confluence space" />
            
            {/* Health Score Widget */}
            <HealthScore data={dashboardData.health} />
            
            {/* Issue List */}
            <IssueList data={dashboardData.links} />
            
            {/* Recommendations Panel */}
            <Recommendations data={dashboardData.recommendations} />
            
            {/* Refresh Button */}
            <Button 
                text="🔄 Refresh Data" 
                onClick={handleRefresh}
                appearance="primary"
            />
        </Fragment>
    );
};

ForgeReconciler.render(
    <React.StrictMode>
        <Dashboard />
    </React.StrictMode>
);
```

---

### **Health Score Widget**

**File:** `forge-app/src/dashboard/health-score.jsx`

**Purpose:** Display overall space health score with color-coded visualization

**Complete Implementation:**

```jsx
import React from "react";
import { Text, StatusLozenge, Fragment } from "@forge/react";

/**
 * Health Score Widget Component
 * 
 * Displays:
 * - Overall health score (0-100)
 * - Color-coded status (green/yellow/red)
 * - Trend indicator (improving/declining/stable)
 */
const HealthScore = ({ data }) => {
    const { qualityScore, trend, details } = data;
    
    /**
     * Get color based on score
     */
    const getScoreColor = (score) => {
        if (score >= 80) return "success";  // Green
        if (score >= 50) return "moved";    // Yellow
        return "removed";                    // Red
    };
    
    /**
     * Get health label
     */
    const getHealthLabel = (score) => {
        if (score >= 80) return "Excellent";
        if (score >= 50) return "Good";
        return "Needs Attention";
    };
    
    /**
     * Get trend icon
     */
    const getTrendIcon = (trend) => {
        if (trend === "improving") return "📈";
        if (trend === "declining") return "📉";
        return "➡️";
    };
    
    return (
        <Fragment>
            <Text content="## 🏥 Space Health" />
            
            {/* Main Health Score */}
            <StatusLozenge 
                text={`${qualityScore}/100 - ${getHealthLabel(qualityScore)}`}
                appearance={getScoreColor(qualityScore)}
            />
            
            {/* Trend Indicator */}
            <Text content={`${getTrendIcon(trend)} Trend: ${trend}`} />
            
            {/* Health Details */}
            <Text content="**Health Breakdown:**" />
            <Text content={`- Content Quality: ${details.contentQuality}/100`} />
            <Text content={`- Link Health: ${details.linkHealth}/100`} />
            <Text content={`- Freshness Score: ${details.freshness}/100`} />
            <Text content={`- Structure Quality: ${details.structure}/100`} />
        </Fragment>
    );
};

export default HealthScore;
```

---

### **Issue List Component**

**File:** `forge-app/src/dashboard/issue-list.jsx`

**Purpose:** Display detected issues with one-click fix actions

**Complete Implementation:**

```jsx
import React, { useState } from "react";
import { Text, Button, Fragment, Table, Head, Row, Cell } from "@forge/react";
import { invoke } from "@forge/bridge";

/**
 * Issue List Component
 * 
 * Displays:
 * - Broken links with severity
 * - Outdated pages
 * - One-click fix buttons
 */
const IssueList = ({ data }) => {
    const [fixing, setFixing] = useState({});
    
    const { brokenLinks, outdatedPages } = data;
    
    /**
     * Handle fix button click
     */
    const handleFix = async (issueId, issueType) => {
        setFixing({ ...fixing, [issueId]: true });
        
        try {
            if (issueType === "broken_link") {
                await invoke("linkFixerAgent", { 
                    pageId: issueId, 
                    autoFix: true 
                });
            }
            // Refresh dashboard after fix
            window.location.reload();
        } catch (error) {
            console.error("Fix failed:", error);
            alert("Failed to fix issue: " + error.message);
        } finally {
            setFixing({ ...fixing, [issueId]: false });
        }
    };
    
    return (
        <Fragment>
            <Text content="## 🔗 Detected Issues" />
            
            {/* Broken Links Table */}
            <Text content="### Broken Links" />
            <Table>
                <Head>
                    <Cell>
                        <Text>Page</Text>
                    </Cell>
                    <Cell>
                        <Text>Broken Link</Text>
                    </Cell>
                    <Cell>
                        <Text>Severity</Text>
                    </Cell>
                    <Cell>
                        <Text>Action</Text>
                    </Cell>
                </Head>
                {brokenLinks.map(link => (
                    <Row key={link.id}>
                        <Cell>
                            <Text>{link.pageTitle}</Text>
                        </Cell>
                        <Cell>
                            <Text>{link.url}</Text>
                        </Cell>
                        <Cell>
                            <Text>{link.severity}</Text>
                        </Cell>
                        <Cell>
                            <Button 
                                text={fixing[link.id] ? "Fixing..." : "Fix"}
                                onClick={() => handleFix(link.pageId, "broken_link")}
                                isDisabled={fixing[link.id]}
                            />
                        </Cell>
                    </Row>
                ))}
            </Table>
            
            {/* Outdated Pages List */}
            <Text content="### Outdated Pages" />
            {outdatedPages.map(page => (
                <Fragment key={page.id}>
                    <Text content={`- **${page.title}** (last updated: ${page.lastModified})`} />
                </Fragment>
            ))}
        </Fragment>
    );
};

export default IssueList;
```

---

## 🧪 **Testing Frontend Components**

### **Unit Testing Rovo Agents**

**File:** `forge-app/tests/rovo-agents.test.js`

**Purpose:** Test Rovo agent logic independently

```javascript
import { contentAnalyzerAgent } from "../src/rovo-agents/content-analyzer-agent";

describe("Content Analyzer Agent", () => {
    test("should analyze page and return quality score", async () => {
        const mockContext = {
            pageId: "12345",
            spaceKey: "TEST"
        };
        
        const result = await contentAnalyzerAgent(mockContext);
        
        expect(result.type).toBe("success");
        expect(result.data.qualityScore).toBeGreaterThanOrEqual(0);
        expect(result.data.qualityScore).toBeLessThanOrEqual(100);
    });
});
```

### **Manual Testing in Confluence**

**When:** Day 10-12  
**How:**

1. **Deploy to test instance:**
   ```powershell
   forge deploy
   forge install --site gmwllc0320.atlassian.net
   ```

2. **Test each Rovo agent:**
   - Open Confluence page
   - Trigger Content Analyzer
   - Verify quality score appears
   - Test Link Fixer with broken links
   - Check recommendations generated

3. **Test Dashboard UI:**
   - Navigate to space page
   - Verify dashboard appears
   - Check health score displays correctly
   - Test one-click fix buttons

---

## 🚀 **Deployment**

### **Deploy to Atlassian Forge**

**When:** Day 18 (Hackathon submission)  
**How:**

```powershell
cd forge-app

# 1. Build app
npm run build

# 2. Deploy to Forge platform
forge deploy

# 3. Install to test instance
forge install --site gmwllc0320.atlassian.net

# 4. View logs
forge logs --follow
```

### **Submit to Hackathon**

**When:** Day 18  
**Checklist:**

- ✅ All 3 Rovo agents working
- ✅ Dashboard UI displays correctly
- ✅ Demo video recorded (3-5 minutes)
- ✅ GitHub repository public
- ✅ README.md with setup instructions
- ✅ Submit to Atlassian Codegeist portal

---

## 🔧 **Troubleshooting**

### **Common Frontend Issues**

| Issue | Solution |
|-------|----------|
| Forge CLI not authenticated | Run `forge login` again |
| Rovo agent not responding | Check `forge logs` for errors |
| Dashboard not loading | Verify `manifest.yml` modules configured |
| Shared-core call fails | Check `SHARED_CORE_URL` environment variable |
| Permission denied errors | Add required scopes to `manifest.yml` |

---

## 📚 **Next Steps**

After completing frontend:
1. ✅ Frontend complete (THIS GUIDE)
2. ➡️ **Continue to BACKEND_DEVELOPMENT_GUIDE.md** for shared-core and production Python agents
3. Test integration between frontend and backend
4. Deploy hackathon submission

---

**Guide Complete!** Frontend development covers Rovo agents + Dashboard UI. For backend development (shared-core, Python agents, FastAPI), see **BACKEND_DEVELOPMENT_GUIDE.md**.
