# Confluence AI Content Intelligence - Technical Specification
## For AI Coding Agents: Claude Code & VS Code Copilot

**Project Name:** Confluence Content Intelligence  
**Version:** 1.0.0 MVP  
**Target Platform:** Atlassian Forge (Confluence Cloud)  
**Development Timeline:** Nov 13 - Dec 2, 2024 (19 days)  
**Developer:** Solo founder with technical capabilities  
**AI Assistants:** Claude Code, VS Code Copilot

---

## 🎯 PROJECT OVERVIEW

### Product Vision
AI-powered Confluence app that automatically analyzes content health, detects stale pages, identifies broken links, and recommends cleanup actions—eliminating manual content audits.

### Core Value Proposition
"Install our app and instantly see which Confluence pages are outdated, which links are broken, and what should be archived—with AI-powered recommendations and one-click actions. No configuration required."

### Success Criteria
By Dec 2, 2024:
- ✅ Functional Forge app deployed to Confluence Cloud
- ✅ Dashboard displays content health scores for all pages
- ✅ AI algorithm accurately identifies stale content
- ✅ Broken link detection working
- ✅ Email digest configured and sending
- ✅ Performance acceptable (< 10 minutes for 1,000 pages)

---

## 🏗️ TECHNICAL ARCHITECTURE

### High-Level System Design

```
┌─────────────────────────────────────────────────────────┐
│                    CONFLUENCE CLOUD                      │
│  (User's Confluence Instance)                           │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ Forge Runtime Environment
                     │
┌────────────────────▼────────────────────────────────────┐
│                 FORGE APPLICATION                        │
│                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │   Frontend   │  │   Backend    │  │   Storage    │ │
│  │   (UI Kit)   │◄─┤  (Functions) │◄─┤  (Forge DB)  │ │
│  └──────────────┘  └──────────────┘  └──────────────┘ │
│                           │                              │
│                           │                              │
│  ┌────────────────────────▼─────────────────────────┐  │
│  │         Core Processing Engine                    │  │
│  │  ┌──────────────┐  ┌──────────────┐            │  │
│  │  │   Scoring    │  │  Link        │            │  │
│  │  │   Algorithm  │  │  Analyzer    │            │  │
│  │  └──────────────┘  └──────────────┘            │  │
│  │  ┌──────────────┐  ┌──────────────┐            │  │
│  │  │   Stale      │  │  Email       │            │  │
│  │  │   Detector   │  │  Digest      │            │  │
│  │  └──────────────┘  └──────────────┘            │  │
│  └──────────────────────────────────────────────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ Confluence REST API v2
                     │
┌────────────────────▼────────────────────────────────────┐
│              CONFLUENCE REST API                         │
│  - Get pages metadata                                    │
│  - Get page content                                      │
│  - Get page analytics                                    │
│  - Archive pages                                         │
│  - Send emails                                           │
└──────────────────────────────────────────────────────────┘
```

### Component Responsibilities

**1. Frontend (Forge UI Kit)**
- Dashboard display
- Configuration interface
- Action buttons (archive, refresh)
- Loading states
- Error messages

**2. Backend (Forge Functions)**
- API orchestration
- Rate limit management
- Data processing
- Scheduled tasks (email digest)
- Business logic

**3. Storage (Forge Storage API)**
- Cached page metadata
- Health scores
- User preferences
- Analysis history

**4. Scoring Algorithm**
- Calculate content health scores
- Weighted multi-signal analysis
- Return 0-100 score with reasoning

**5. Stale Content Detector**
- Identify outdated pages
- Categorize by severity
- Generate recommendations

**6. Link Analyzer**
- Extract links from page content
- Validate link targets
- Categorize broken links by severity

**7. Email Digest**
- Generate weekly summaries
- Format HTML emails
- Schedule delivery

---

## 💻 TECHNOLOGY STACK

### Core Platform
```yaml
Platform: Atlassian Forge
Forge Version: Latest stable (forge CLI)
Runtime: Node.js 18.x
Deployment: Forge Cloud (managed by Atlassian)
```

### Programming Languages
```yaml
Primary: TypeScript (strongly recommended for type safety)
Alternative: JavaScript ES6+ (if TypeScript adds complexity)
```

### Frontend Framework
```yaml
UI Framework: Forge UI Kit 2.0
Component Library: @forge/ui
Styling: Forge native components (no custom CSS needed)
State Management: Built-in Forge UI hooks (useState)
```

### Backend Framework
```yaml
Functions: Forge Functions (serverless)
HTTP Client: Forge API client (@forge/api)
Scheduling: Forge Scheduled Triggers
Background Jobs: Forge Queue (if needed for large instances)
```

### APIs & Services
```yaml
Confluence API: REST API v2
Authentication: Forge managed (no manual auth required)
Rate Limiting: Built-in Forge rate limiting
Email: Forge Email API
```

### Data Storage
```yaml
Primary Storage: Forge Storage API (key-value store)
Caching Strategy: Store metadata to reduce API calls
Data Format: JSON
Max Storage: 5GB (Forge limit)
```

### Development Tools
```yaml
Package Manager: npm or yarn
Build System: Forge CLI (handles bundling)
Version Control: Git
Code Editor: VS Code (with Copilot)
Testing: Jest (unit tests)
Linting: ESLint
Formatting: Prettier
```

### External Dependencies (Minimal)
```yaml
Required:
  - @forge/api: ^3.0.0
  - @forge/ui: ^1.0.0
  - @forge/storage: ^1.0.0

Optional (add only if needed):
  - date-fns: ^2.30.0 (date manipulation)
  - lodash: ^4.17.21 (utility functions)
  
Avoid:
  - Heavy ML libraries (run server-side if needed)
  - Large dependencies (Forge has size limits)
```

### AI/NLP Approach (For Scoring Algorithm)
```yaml
Phase 1 (MVP - Dec 2):
  - Simple heuristics and keyword matching
  - No external AI APIs (to avoid costs/complexity)
  - Rule-based temporal detection
  
Phase 2 (Post-MVP):
  - OpenAI API for advanced NLP
  - Content quality analysis
  - Semantic similarity detection
```

---

## 📁 PROJECT STRUCTURE

### Root Directory Layout
```
confluence-content-intelligence/
│
├── manifest.yml                    # Forge app configuration
├── package.json                    # Dependencies and scripts
├── tsconfig.json                   # TypeScript configuration
├── .eslintrc.js                    # Linting rules
├── .prettierrc                     # Code formatting rules
├── .gitignore                      # Git ignore patterns
├── README.md                       # Project documentation
│
├── src/                            # Source code
│   ├── index.tsx                   # Main entry point
│   │
│   ├── frontend/                   # UI components
│   │   ├── Dashboard.tsx           # Main dashboard component
│   │   ├── PageList.tsx            # Page list with scores
│   │   ├── StaleContentView.tsx   # Stale content recommendations
│   │   ├── BrokenLinksView.tsx    # Broken links display
│   │   ├── SettingsView.tsx       # App settings/configuration
│   │   └── components/             # Reusable UI components
│   │       ├── HealthScore.tsx    # Health score display
│   │       ├── StatusBadge.tsx    # Status indicators
│   │       ├── LoadingSpinner.tsx # Loading states
│   │       └── ErrorMessage.tsx   # Error displays
│   │
│   ├── backend/                    # Server-side functions
│   │   ├── resolvers/              # API resolvers
│   │   │   ├── analyzeContent.ts  # Content analysis endpoint
│   │   │   ├── getHealthScore.ts  # Fetch health scores
│   │   │   ├── archivePage.ts     # Archive page action
│   │   │   └── refreshData.ts     # Refresh analysis
│   │   │
│   │   ├── triggers/               # Scheduled tasks
│   │   │   └── weeklyDigest.ts    # Email digest scheduler
│   │   │
│   │   └── webhooks/               # Event handlers (optional)
│   │       └── pageUpdated.ts     # Handle page updates
│   │
│   ├── services/                   # Business logic services
│   │   ├── confluenceService.ts   # Confluence API wrapper
│   │   ├── scoringService.ts      # Health scoring logic
│   │   ├── staleDetectionService.ts # Stale content detection
│   │   ├── linkAnalysisService.ts # Broken link detection
│   │   ├── emailService.ts        # Email generation/sending
│   │   └── cacheService.ts        # Caching logic
│   │
│   ├── utils/                      # Utility functions
│   │   ├── rateLimiter.ts         # Rate limit handling
│   │   ├── dateHelpers.ts         # Date calculations
│   │   ├── textAnalysis.ts        # Text processing utilities
│   │   ├── logger.ts              # Logging utility
│   │   └── constants.ts           # App constants
│   │
│   ├── types/                      # TypeScript type definitions
│   │   ├── page.ts                # Page-related types
│   │   ├── score.ts               # Score-related types
│   │   ├── config.ts              # Configuration types
│   │   └── api.ts                 # API response types
│   │
│   └── config/                     # Configuration files
│       ├── scoring.config.ts      # Scoring algorithm config
│       ├── staleDetection.config.ts # Stale detection rules
│       └── email.config.ts        # Email templates
│
├── tests/                          # Test files
│   ├── unit/                       # Unit tests
│   │   ├── scoringService.test.ts
│   │   ├── linkAnalysis.test.ts
│   │   └── dateHelpers.test.ts
│   │
│   └── integration/                # Integration tests
│       └── confluenceAPI.test.ts
│
├── docs/                           # Documentation
│   ├── ARCHITECTURE.md            # Architecture overview
│   ├── API.md                     # API documentation
│   ├── DEPLOYMENT.md              # Deployment guide
│   └── TROUBLESHOOTING.md         # Common issues
│
└── scripts/                        # Build/deployment scripts
    ├── deploy.sh                   # Deployment automation
    └── setup.sh                    # Initial setup
```

### File Naming Conventions
```yaml
Components: PascalCase (Dashboard.tsx, PageList.tsx)
Services: camelCase (scoringService.ts, emailService.ts)
Utils: camelCase (rateLimiter.ts, dateHelpers.ts)
Types: camelCase (page.ts, score.ts)
Tests: [filename].test.ts
Constants: UPPER_SNAKE_CASE (MAX_PAGES_PER_BATCH)
```

---

## 🔧 FORGE MANIFEST CONFIGURATION

### manifest.yml Structure
```yaml
modules:
  # Main dashboard module
  confluence:globalPage:
    - key: content-health-dashboard
      title: Content Health
      icon: https://developer.atlassian.com/platform/forge/images/icons/dashboard-icon.svg
      resolver:
        function: main
      render: native
  
  # Function definitions
  function:
    - key: main
      handler: index.handler
    
    - key: analyze-content
      handler: backend/resolvers/analyzeContent.handler
    
    - key: get-health-scores
      handler: backend/resolvers/getHealthScore.handler
    
    - key: archive-page
      handler: backend/resolvers/archivePage.handler
    
    - key: refresh-data
      handler: backend/resolvers/refreshData.handler
  
  # Scheduled trigger for email digest
  trigger:
    - key: weekly-digest-trigger
      function: weekly-digest
      interval: weekly

# Permissions required
permissions:
  scopes:
    - read:confluence-content.all        # Read pages
    - read:confluence-space.summary      # Read space info
    - write:confluence-content           # Archive pages
    - read:confluence-props              # Read page properties
    - storage:app                        # Forge storage
    - email:send                         # Send emails

# App metadata
app:
  id: ari:cloud:ecosystem::app/[your-app-id]
  name: Confluence Content Intelligence
  description: AI-powered content health monitoring for Confluence
  version: 1.0.0
  runtime:
    name: nodejs18.x
```

---

## 🎨 FRONTEND IMPLEMENTATION GUIDE

### Dashboard Component Structure

**Main Dashboard Layout:**
```
┌──────────────────────────────────────────────────────────┐
│                  CONTENT HEALTH DASHBOARD                 │
├──────────────────────────────────────────────────────────┤
│                                                           │
│  ┌─────────────────────────────────────────────────┐    │
│  │  Overall Health Score: 67 / 100  [🟡 Needs Work] │    │
│  │  Last Analysis: 2 hours ago      [Refresh ↻]    │    │
│  └─────────────────────────────────────────────────┘    │
│                                                           │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐              │
│  │  Healthy │  │  Warning │  │ Critical │              │
│  │   [🟢]   │  │   [🟡]   │  │   [🔴]   │              │
│  │   245    │  │    87    │  │    23    │              │
│  │  pages   │  │  pages   │  │  pages   │              │
│  └──────────┘  └──────────┘  └──────────┘              │
│                                                           │
│  ┌─────────────────────────────────────────────────┐    │
│  │  📊 Quick Stats                                  │    │
│  │  • Broken Links: 156 across 45 pages           │    │
│  │  • Stale Pages: 23 pages not viewed in 6mo+    │    │
│  │  • Draft Pages: 12 unpublished                 │    │
│  └─────────────────────────────────────────────────┘    │
│                                                           │
│  ┌─────────────────────────────────────────────────┐    │
│  │  🚨 Top Issues (AI Recommendations)             │    │
│  │                                                  │    │
│  │  1. "Q2 2023 Planning" - Not viewed in 400 days│    │
│  │     [Archive] [View Page]                       │    │
│  │                                                  │    │
│  │  2. "Legacy API Docs" - 23 broken links         │    │
│  │     [Review Links] [View Page]                  │    │
│  │                                                  │    │
│  │  3. "Team Meeting Notes" - Contains "2022"      │    │
│  │     [Archive] [View Page]                       │    │
│  │                                                  │    │
│  │  [View All Recommendations →]                   │    │
│  └─────────────────────────────────────────────────┘    │
│                                                           │
│  ┌─────────────────────────────────────────────────┐    │
│  │  ⚙️  Settings                                     │    │
│  │  • Email Digest: [✓] Enabled (Weekly on Mondays)│    │
│  │  • Recipients: admin@company.com                │    │
│  │  • Scoring Sensitivity: Medium                  │    │
│  │  [Configure →]                                   │    │
│  └─────────────────────────────────────────────────┘    │
│                                                           │
└──────────────────────────────────────────────────────────┘
```

### UI Kit Components to Use

**Layout Components:**
- `Fragment` - Root container
- `Text` - Text display
- `Heading` - Section headers
- `Table` - Data tables
- `StatusLozenge` - Status badges

**Interactive Components:**
- `Button` - Action buttons
- `ButtonSet` - Button groups
- `Toggle` - Enable/disable settings
- `Select` - Dropdown selections
- `DatePicker` - Date selection

**Data Display:**
- `Badge` - Count indicators
- `Icon` - Visual indicators
- `Tag` - Labels/categories
- `ProgressBar` - Loading states
- `EmptyState` - No data states

**Feedback:**
- `Banner` - Success/error messages
- `InlineMessage` - Contextual info
- `ModalDialog` - Confirmations
- `Spinner` - Loading indicator

### State Management Pattern

**Use Forge UI Hooks:**
```typescript
import { useState, useEffect } from '@forge/ui';

// Component state
const [healthScore, setHealthScore] = useState(null);
const [isLoading, setIsLoading] = useState(true);
const [error, setError] = useState(null);

// Load data on mount
useEffect(() => {
  loadHealthData();
}, []);

// Refresh handler
const handleRefresh = async () => {
  setIsLoading(true);
  await loadHealthData();
  setIsLoading(false);
};
```

### Navigation Structure

**Main Navigation:**
1. **Dashboard** (default view)
   - Overall health
   - Quick stats
   - Top issues

2. **Stale Content** (tab/button)
   - List of stale pages
   - Bulk archive options
   - Sorting/filtering

3. **Broken Links** (tab/button)
   - Pages with broken links
   - Link details
   - Fix recommendations

4. **Settings** (tab/button)
   - Email preferences
   - Scoring sensitivity
   - Analysis schedule

---

## ⚙️ BACKEND IMPLEMENTATION GUIDE

### Service Layer Architecture

**Service Pattern:**
Each service should be:
- **Single Responsibility** - Does one thing well
- **Stateless** - No shared state between calls
- **Testable** - Pure functions where possible
- **Error Handling** - Try/catch with meaningful errors

### Confluence Service (API Wrapper)

**Purpose:** Abstract Confluence REST API calls

**Key Functions:**
```typescript
class ConfluenceService {
  // Get all pages in space
  async getAllPages(spaceKey: string): Promise<Page[]>
  
  // Get page by ID
  async getPageById(pageId: string): Promise<Page>
  
  // Get page content (HTML)
  async getPageContent(pageId: string): Promise<string>
  
  // Get page metadata (views, last updated)
  async getPageMetadata(pageId: string): Promise<PageMetadata>
  
  // Archive page
  async archivePage(pageId: string): Promise<void>
  
  // Get space analytics
  async getSpaceAnalytics(spaceKey: string): Promise<Analytics>
  
  // Rate limit handling
  private async rateLimitedRequest(request: Function): Promise<any>
}
```

**Rate Limiting Strategy:**
```typescript
// Queue approach for large batches
class RateLimiter {
  private queue: Request[] = [];
  private processing: boolean = false;
  
  async enqueue(request: Request): Promise<void> {
    this.queue.push(request);
    if (!this.processing) {
      this.processQueue();
    }
  }
  
  private async processQueue(): Promise<void> {
    this.processing = true;
    while (this.queue.length > 0) {
      const request = this.queue.shift();
      await this.executeWithDelay(request, 100); // 100ms delay
    }
    this.processing = false;
  }
}
```

### Scoring Service (Health Algorithm)

**Purpose:** Calculate content health scores

**Scoring Algorithm Logic:**
```typescript
interface ScoreComponents {
  recencyScore: number;      // 0-100 based on last update
  popularityScore: number;   // 0-100 based on views
  completenessScore: number; // 0-100 based on content quality
}

interface HealthScore {
  overallScore: number;      // 0-100 weighted average
  components: ScoreComponents;
  category: 'healthy' | 'warning' | 'critical';
  reasoning: string;         // Human-readable explanation
}

class ScoringService {
  // Main scoring function
  calculateHealthScore(page: Page, metadata: PageMetadata): HealthScore {
    const recency = this.calculateRecencyScore(metadata.lastUpdated);
    const popularity = this.calculatePopularityScore(metadata.views);
    const completeness = this.calculateCompletenessScore(page.content);
    
    // Weighted average (customizable)
    const overall = (
      recency * 0.50 +        // 50% weight on recency
      popularity * 0.30 +     // 30% weight on popularity
      completeness * 0.20     // 20% weight on completeness
    );
    
    return {
      overallScore: overall,
      components: { recency, popularity, completeness },
      category: this.categorizeScore(overall),
      reasoning: this.generateReasoning(recency, popularity, completeness)
    };
  }
  
  // Recency scoring (days since last update)
  private calculateRecencyScore(lastUpdated: Date): number {
    const daysSinceUpdate = this.getDaysSince(lastUpdated);
    
    if (daysSinceUpdate <= 30) return 100;      // Updated this month
    if (daysSinceUpdate <= 90) return 80;       // Updated this quarter
    if (daysSinceUpdate <= 180) return 60;      // Updated this half
    if (daysSinceUpdate <= 365) return 40;      // Updated this year
    if (daysSinceUpdate <= 730) return 20;      // Updated within 2 years
    return 0;                                   // 2+ years old
  }
  
  // Popularity scoring (views in last 90 days)
  private calculatePopularityScore(views90days: number): number {
    // Logarithmic scale (high views don't dominate score)
    if (views90days === 0) return 0;
    if (views90days <= 5) return 20;
    if (views90days <= 25) return 40;
    if (views90days <= 100) return 60;
    if (views90days <= 500) return 80;
    return 100;
  }
  
  // Completeness scoring (content quality)
  private calculateCompletenessScore(content: string): number {
    const wordCount = this.countWords(content);
    const hasImages = this.hasImages(content);
    const hasLinks = this.hasLinks(content);
    const hasHeadings = this.hasHeadings(content);
    
    let score = 0;
    
    // Word count (40 points)
    if (wordCount >= 500) score += 40;
    else if (wordCount >= 200) score += 30;
    else if (wordCount >= 100) score += 20;
    else if (wordCount >= 50) score += 10;
    
    // Rich content (60 points)
    if (hasImages) score += 20;
    if (hasLinks) score += 20;
    if (hasHeadings) score += 20;
    
    return score;
  }
  
  // Categorize overall score
  private categorizeScore(score: number): 'healthy' | 'warning' | 'critical' {
    if (score >= 75) return 'healthy';
    if (score >= 40) return 'warning';
    return 'critical';
  }
  
  // Generate human-readable reasoning
  private generateReasoning(
    recency: number, 
    popularity: number, 
    completeness: number
  ): string {
    const issues: string[] = [];
    
    if (recency < 40) issues.push('not updated recently');
    if (popularity < 40) issues.push('low view count');
    if (completeness < 40) issues.push('minimal content');
    
    if (issues.length === 0) {
      return 'Page is healthy: recently updated, actively viewed, and complete.';
    }
    
    return `Page needs attention: ${issues.join(', ')}.`;
  }
}
```

**Scoring Configuration (Adjustable):**
```typescript
// config/scoring.config.ts
export const SCORING_CONFIG = {
  weights: {
    recency: 0.50,
    popularity: 0.30,
    completeness: 0.20
  },
  thresholds: {
    healthy: 75,
    warning: 40,
    critical: 0
  },
  recencyBuckets: {
    excellent: 30,    // days
    good: 90,
    fair: 180,
    poor: 365,
    critical: 730
  },
  popularityBuckets: {
    high: 500,        // views in 90 days
    medium: 100,
    low: 25,
    veryLow: 5
  }
};
```

### Stale Content Detection Service

**Purpose:** Identify pages that should be archived

**Detection Logic:**
```typescript
interface StaleDetectionResult {
  isStale: boolean;
  confidence: 'high' | 'medium' | 'low';
  reasons: string[];
  recommendation: 'archive' | 'review' | 'keep';
}

class StaleDetectionService {
  // Main detection function
  detectStaleContent(
    page: Page, 
    metadata: PageMetadata,
    healthScore: HealthScore
  ): StaleDetectionResult {
    const reasons: string[] = [];
    let confidence: 'high' | 'medium' | 'low' = 'low';
    
    // Check multiple signals
    const hasLowScore = healthScore.overallScore < 40;
    const notViewedRecently = metadata.views90days < 5;
    const notUpdatedRecently = this.getDaysSince(metadata.lastUpdated) > 180;
    const hasTemporalLanguage = this.detectTemporalLanguage(page.content);
    const hasNoIncomingLinks = metadata.incomingLinks === 0;
    
    // Build reasoning
    if (hasLowScore) reasons.push('Low health score');
    if (notViewedRecently) reasons.push('Rarely viewed (< 5 views in 90 days)');
    if (notUpdatedRecently) reasons.push('Not updated in 6+ months');
    if (hasTemporalLanguage) reasons.push('Contains outdated temporal references');
    if (hasNoIncomingLinks) reasons.push('No other pages link to this');
    
    // Determine confidence
    const signalCount = reasons.length;
    if (signalCount >= 4) confidence = 'high';
    else if (signalCount >= 2) confidence = 'medium';
    else confidence = 'low';
    
    // Make recommendation
    let recommendation: 'archive' | 'review' | 'keep';
    if (confidence === 'high' && hasLowScore) {
      recommendation = 'archive';
    } else if (confidence === 'medium' || hasLowScore) {
      recommendation = 'review';
    } else {
      recommendation = 'keep';
    }
    
    return {
      isStale: signalCount >= 2,
      confidence,
      reasons,
      recommendation
    };
  }
  
  // Detect temporal language (simple keyword approach for MVP)
  private detectTemporalLanguage(content: string): boolean {
    const temporalPatterns = [
      /\b(2019|2020|2021|2022|2023)\b/i,  // Specific years
      /\b(last year|this year)\b/i,        // Relative years
      /\b(Q[1-4]\s+20\d{2})\b/i,          // Quarterly references
      /\b(january|february|march|april|may|june|july|august|september|october|november|december)\s+20\d{2}\b/i
    ];
    
    return temporalPatterns.some(pattern => pattern.test(content));
  }
}
```

### Link Analysis Service

**Purpose:** Detect and categorize broken links

**Link Detection Logic:**
```typescript
interface LinkAnalysisResult {
  totalLinks: number;
  brokenLinks: BrokenLink[];
  linkHealth: 'good' | 'warning' | 'critical';
}

interface BrokenLink {
  url: string;
  linkText: string;
  reason: 'page_deleted' | 'page_archived' | 'permission_denied' | 'invalid_url';
  severity: 'high' | 'medium' | 'low';
}

class LinkAnalysisService {
  // Main analysis function
  async analyzePage(pageId: string, content: string): Promise<LinkAnalysisResult> {
    const links = this.extractLinks(content);
    const brokenLinks: BrokenLink[] = [];
    
    // Validate each link
    for (const link of links) {
      const isValid = await this.validateLink(link);
      if (!isValid) {
        brokenLinks.push({
          url: link.url,
          linkText: link.text,
          reason: await this.determineBrokenReason(link.url),
          severity: this.determineSeverity(link)
        });
      }
    }
    
    // Determine overall link health
    const linkHealth = this.determineOverallHealth(
      links.length, 
      brokenLinks.length
    );
    
    return {
      totalLinks: links.length,
      brokenLinks,
      linkHealth
    };
  }
  
  // Extract links from page content (HTML)
  private extractLinks(htmlContent: string): Link[] {
    const links: Link[] = [];
    
    // Parse HTML for <a> tags (Confluence internal links)
    const linkRegex = /<a[^>]+href=["']([^"']+)["'][^>]*>([^<]*)<\/a>/g;
    let match;
    
    while ((match = linkRegex.exec(htmlContent)) !== null) {
      links.push({
        url: match[1],
        text: match[2],
        type: this.determineLinkType(match[1])
      });
    }
    
    return links;
  }
  
  // Validate link (check if target exists)
  private async validateLink(link: Link): Promise<boolean> {
    if (link.type === 'external') {
      return true; // Don't validate external links in MVP
    }
    
    // For internal Confluence links, check if page exists
    try {
      const pageId = this.extractPageId(link.url);
      await this.confluenceService.getPageById(pageId);
      return true;
    } catch (error) {
      return false;
    }
  }
  
  // Determine why link is broken
  private async determineBrokenReason(url: string): Promise<BrokenLink['reason']> {
    // Check if page deleted, archived, or permission issue
    try {
      const pageId = this.extractPageId(url);
      await this.confluenceService.getPageById(pageId);
      return 'permission_denied'; // If we get here, might be permissions
    } catch (error) {
      if (error.status === 404) return 'page_deleted';
      if (error.status === 403) return 'permission_denied';
      return 'invalid_url';
    }
  }
  
  // Determine severity of broken link
  private determineSeverity(link: Link): BrokenLink['severity'] {
    // High-traffic pages or important keywords
    const importantKeywords = ['api', 'documentation', 'guide', 'tutorial'];
    const isImportant = importantKeywords.some(keyword => 
      link.text.toLowerCase().includes(keyword)
    );
    
    if (isImportant) return 'high';
    if (link.type === 'internal') return 'medium';
    return 'low';
  }
  
  // Overall link health
  private determineOverallHealth(
    totalLinks: number, 
    brokenCount: number
  ): 'good' | 'warning' | 'critical' {
    if (totalLinks === 0) return 'good';
    
    const brokenPercentage = (brokenCount / totalLinks) * 100;
    
    if (brokenPercentage <= 5) return 'good';
    if (brokenPercentage <= 20) return 'warning';
    return 'critical';
  }
}
```

### Email Service

**Purpose:** Generate and send weekly digest emails

**Email Template:**
```typescript
interface EmailDigest {
  recipient: string;
  subject: string;
  htmlBody: string;
}

class EmailService {
  // Generate weekly digest
  async generateWeeklyDigest(
    healthScores: HealthScore[],
    stalePages: StaleDetectionResult[],
    brokenLinks: LinkAnalysisResult[]
  ): Promise<EmailDigest> {
    const overallScore = this.calculateAverageScore(healthScores);
    const trend = this.calculateTrend(overallScore);
    
    const htmlBody = `
      <!DOCTYPE html>
      <html>
      <head>
        <style>
          body { font-family: Arial, sans-serif; line-height: 1.6; }
          .header { background: #0052CC; color: white; padding: 20px; }
          .score { font-size: 48px; font-weight: bold; }
          .status { padding: 10px; border-radius: 5px; margin: 10px 0; }
          .critical { background: #FFEBE6; border-left: 4px solid #DE350B; }
          .warning { background: #FFFAE6; border-left: 4px solid #FFAB00; }
          .good { background: #E3FCEF; border-left: 4px solid #00875A; }
          .action-button { 
            background: #0052CC; 
            color: white; 
            padding: 10px 20px; 
            text-decoration: none; 
            border-radius: 3px; 
          }
        </style>
      </head>
      <body>
        <div class="header">
          <h1>Confluence Content Health Report</h1>
          <p>Weekly digest for ${new Date().toLocaleDateString()}</p>
        </div>
        
        <div style="padding: 20px;">
          <h2>Overall Health Score</h2>
          <div class="score" style="color: ${this.getScoreColor(overallScore)}">
            ${overallScore} / 100
          </div>
          <p>${trend}</p>
          
          <h2>Quick Stats</h2>
          <ul>
            <li>Healthy Pages: ${this.countByCategory(healthScores, 'healthy')}</li>
            <li>Warning Pages: ${this.countByCategory(healthScores, 'warning')}</li>
            <li>Critical Pages: ${this.countByCategory(healthScores, 'critical')}</li>
            <li>Broken Links: ${this.countTotalBrokenLinks(brokenLinks)}</li>
          </ul>
          
          <h2>Top 5 Pages Needing Attention</h2>
          ${this.generateTopIssuesHTML(stalePages.slice(0, 5))}
          
          <div style="margin-top: 30px;">
            <a href="${this.getDashboardUrl()}" class="action-button">
              View Full Dashboard →
            </a>
          </div>
        </div>
      </body>
      </html>
    `;
    
    return {
      recipient: await this.getAdminEmail(),
      subject: `[Confluence] Content Health Report - Score: ${overallScore}/100`,
      htmlBody
    };
  }
  
  // Send email via Forge API
  async sendEmail(digest: EmailDigest): Promise<void> {
    await forgeEmail.send({
      to: digest.recipient,
      subject: digest.subject,
      html: digest.htmlBody
    });
  }
}
```

### Cache Service

**Purpose:** Reduce API calls and improve performance

**Caching Strategy:**
```typescript
interface CacheEntry<T> {
  data: T;
  timestamp: number;
  expiresIn: number; // milliseconds
}

class CacheService {
  // Cache page metadata (expires in 1 hour)
  async cachePageMetadata(pageId: string, metadata: PageMetadata): Promise<void> {
    await storage.set(`page:${pageId}:metadata`, {
      data: metadata,
      timestamp: Date.now(),
      expiresIn: 60 * 60 * 1000 // 1 hour
    });
  }
  
  // Get cached metadata
  async getCachedPageMetadata(pageId: string): Promise<PageMetadata | null> {
    const cached = await storage.get(`page:${pageId}:metadata`);
    if (!cached) return null;
    
    // Check if expired
    if (Date.now() - cached.timestamp > cached.expiresIn) {
      await this.invalidateCache(`page:${pageId}:metadata`);
      return null;
    }
    
    return cached.data;
  }
  
  // Cache health scores (expires in 24 hours)
  async cacheHealthScores(scores: HealthScore[]): Promise<void> {
    await storage.set('health:scores', {
      data: scores,
      timestamp: Date.now(),
      expiresIn: 24 * 60 * 60 * 1000 // 24 hours
    });
  }
  
  // Invalidate specific cache
  async invalidateCache(key: string): Promise<void> {
    await storage.delete(key);
  }
  
  // Clear all caches
  async clearAllCaches(): Promise<void> {
    const keys = await storage.query().getMany();
    for (const key of keys) {
      await storage.delete(key);
    }
  }
}
```

---

## 🔄 DATA FLOW DIAGRAMS

### Initial Analysis Flow (First Run)

```
User Installs App
       │
       ▼
Frontend: Display Loading State
       │
       ▼
Backend: Trigger analyzeContent()
       │
       ├─► Fetch all pages from Confluence API
       │   (Rate limited, batched requests)
       │
       ├─► For each page:
       │   ├─► Calculate health score
       │   ├─► Detect stale content
       │   ├─► Analyze links
       │   └─► Store results in cache
       │
       ▼
Backend: Return aggregated results
       │
       ▼
Frontend: Display Dashboard
       │
       └─► Show health scores, stats, recommendations
```

### Refresh Analysis Flow

```
User Clicks "Refresh" Button
       │
       ▼
Frontend: Show loading indicator
       │
       ▼
Backend: Trigger refreshData()
       │
       ├─► Check cache timestamps
       │
       ├─► Fetch only updated pages (since last analysis)
       │
       ├─► Recalculate scores for updated pages
       │
       ├─► Update cache
       │
       ▼
Backend: Return updated results
       │
       ▼
Frontend: Update Dashboard
```

### Archive Page Flow

```
User Clicks "Archive" on Stale Page
       │
       ▼
Frontend: Show confirmation dialog
       │
User Confirms ──► Backend: archivePage()
       │              │
       │              ├─► Call Confluence API to archive
       │              │
       │              ├─► Update cache (remove page)
       │              │
       │              ▼
       │         Backend: Return success
       │              │
       ▼              ▼
Frontend: Show success message + refresh dashboard
```

### Weekly Email Digest Flow

```
Scheduled Trigger (Every Monday 9am)
       │
       ▼
Backend: weeklyDigest()
       │
       ├─► Fetch latest health scores from cache
       │
       ├─► Generate email HTML
       │
       ├─► Send email via Forge API
       │
       └─► Log delivery status
```

---

## 🧪 TESTING STRATEGY

### Unit Testing Approach

**Test Coverage Goals:**
- Services: 80%+ coverage
- Utils: 90%+ coverage
- Components: 60%+ coverage

**Example Test Structure:**
```typescript
// tests/unit/scoringService.test.ts

import { ScoringService } from '../../src/services/scoringService';

describe('ScoringService', () => {
  let service: ScoringService;
  
  beforeEach(() => {
    service = new ScoringService();
  });
  
  describe('calculateHealthScore', () => {
    it('should return 100 for recently updated, popular page', () => {
      const page = createMockPage({
        lastUpdated: new Date(),
        views90days: 500,
        wordCount: 1000
      });
      
      const score = service.calculateHealthScore(page);
      
      expect(score.overallScore).toBeGreaterThan(90);
      expect(score.category).toBe('healthy');
    });
    
    it('should return low score for old, unpopular page', () => {
      const page = createMockPage({
        lastUpdated: new Date('2020-01-01'),
        views90days: 0,
        wordCount: 50
      });
      
      const score = service.calculateHealthScore(page);
      
      expect(score.overallScore).toBeLessThan(40);
      expect(score.category).toBe('critical');
    });
  });
  
  describe('calculateRecencyScore', () => {
    it('should return 100 for pages updated within 30 days', () => {
      const date = new Date();
      date.setDate(date.getDate() - 15);
      
      const score = service.calculateRecencyScore(date);
      
      expect(score).toBe(100);
    });
    
    it('should return 0 for pages updated over 2 years ago', () => {
      const date = new Date();
      date.setFullYear(date.getFullYear() - 3);
      
      const score = service.calculateRecencyScore(date);
      
      expect(score).toBe(0);
    });
  });
});
```

### Integration Testing

**Test Confluence API Integration:**
```typescript
// tests/integration/confluenceAPI.test.ts

import { ConfluenceService } from '../../src/services/confluenceService';

describe('ConfluenceService Integration', () => {
  let service: ConfluenceService;
  
  beforeAll(() => {
    // Use test Confluence instance
    service = new ConfluenceService({
      baseUrl: process.env.TEST_CONFLUENCE_URL
    });
  });
  
  it('should fetch all pages from test space', async () => {
    const pages = await service.getAllPages('TEST');
    
    expect(pages).toBeDefined();
    expect(pages.length).toBeGreaterThan(0);
    expect(pages[0]).toHaveProperty('id');
    expect(pages[0]).toHaveProperty('title');
  });
  
  it('should handle rate limiting gracefully', async () => {
    const promises = [];
    
    // Make 100 concurrent requests
    for (let i = 0; i < 100; i++) {
      promises.push(service.getPageById('test-page-id'));
    }
    
    // Should not throw rate limit errors
    await expect(Promise.all(promises)).resolves.toBeDefined();
  });
});
```

### Manual Testing Checklist

**Before Dec 2 (Launch Day):**

- [ ] **Installation Test**
  - Fresh install on new Confluence instance
  - App appears in sidebar
  - Permissions granted successfully

- [ ] **Dashboard Test**
  - Dashboard loads without errors
  - Health score displays correctly
  - Stats match actual page counts
  - Refresh button works

- [ ] **Scoring Test**
  - Create test pages with known characteristics
  - Verify scores match expectations
  - Check reasoning is accurate

- [ ] **Stale Content Detection**
  - Old pages correctly identified
  - Recommendations make sense
  - Archive action works

- [ ] **Broken Link Detection**
  - Create page with broken links
  - Verify detection is accurate
  - Check severity categorization

- [ ] **Email Digest**
  - Trigger test email
  - Verify formatting
  - Check all sections present

- [ ] **Performance Test**
  - Test with 100 pages (fast)
  - Test with 1,000 pages (acceptable)
  - Test with 5,000 pages (note timing)

- [ ] **Error Handling**
  - Disconnect internet (show error)
  - Invalid permissions (show message)
  - Rate limit hit (graceful degradation)

---

## 📊 PERFORMANCE OPTIMIZATION

### Optimization Strategies

**1. Batch Processing**
```typescript
// Process pages in batches to avoid timeout
const BATCH_SIZE = 50;

async function analyzeAllPages(pages: Page[]): Promise<HealthScore[]> {
  const results: HealthScore[] = [];
  
  for (let i = 0; i < pages.length; i += BATCH_SIZE) {
    const batch = pages.slice(i, i + BATCH_SIZE);
    const batchResults = await Promise.all(
      batch.map(page => analyzePage(page))
    );
    results.push(...batchResults);
    
    // Show progress
    updateProgress((i + batch.length) / pages.length * 100);
  }
  
  return results;
}
```

**2. Aggressive Caching**
```typescript
// Cache everything that doesn't change often
const CACHE_DURATIONS = {
  pageMetadata: 60 * 60 * 1000,        // 1 hour
  healthScores: 24 * 60 * 60 * 1000,   // 24 hours
  spaceInfo: 7 * 24 * 60 * 60 * 1000,  // 7 days
};
```

**3. Progressive Loading**
```typescript
// Show results as they're calculated
async function progressiveAnalysis(pages: Page[]): Promise<void> {
  for (const page of pages) {
    const score = await analyzePage(page);
    
    // Update UI immediately with partial results
    updateDashboard(score);
  }
}
```

**4. Lazy Link Analysis**
```typescript
// Only analyze links when user requests it
// (Don't do it during initial load)

async function analyzeBrokenLinks(pageId: string): Promise<LinkAnalysisResult> {
  // Check cache first
  const cached = await cache.get(`links:${pageId}`);
  if (cached) return cached;
  
  // Analyze and cache
  const result = await linkAnalyzer.analyze(pageId);
  await cache.set(`links:${pageId}`, result);
  
  return result;
}
```

### Performance Targets

**Initial Analysis:**
- 100 pages: < 2 minutes
- 1,000 pages: < 10 minutes
- 5,000 pages: < 30 minutes

**Dashboard Load:**
- Cached data: < 2 seconds
- Fresh data: < 10 seconds

**Refresh:**
- Incremental refresh: < 1 minute
- Full refresh: Same as initial analysis

---

## 🚨 ERROR HANDLING

### Error Categories

**1. API Errors**
```typescript
class APIError extends Error {
  constructor(
    public status: number,
    public message: string,
    public endpoint: string
  ) {
    super(message);
  }
}

// Handle API errors gracefully
async function safeAPICall<T>(
  apiCall: () => Promise<T>
): Promise<T | null> {
  try {
    return await apiCall();
  } catch (error) {
    if (error instanceof APIError) {
      if (error.status === 404) {
        console.warn('Resource not found:', error.endpoint);
        return null;
      }
      if (error.status === 403) {
        console.error('Permission denied:', error.endpoint);
        throw new Error('Insufficient permissions');
      }
      if (error.status === 429) {
        console.warn('Rate limit hit, retrying...');
        await delay(1000);
        return safeAPICall(apiCall);
      }
    }
    throw error;
  }
}
```

**2. Validation Errors**
```typescript
class ValidationError extends Error {
  constructor(
    public field: string,
    public message: string
  ) {
    super(`Validation failed for ${field}: ${message}`);
  }
}

// Validate input
function validatePageData(page: any): asserts page is Page {
  if (!page.id) {
    throw new ValidationError('id', 'Page ID is required');
  }
  if (!page.title) {
    throw new ValidationError('title', 'Page title is required');
  }
}
```

**3. Business Logic Errors**
```typescript
class BusinessLogicError extends Error {
  constructor(message: string) {
    super(message);
    this.name = 'BusinessLogicError';
  }
}

// Example: Can't archive page with children
function validateArchive(page: Page): void {
  if (page.children && page.children.length > 0) {
    throw new BusinessLogicError(
      'Cannot archive page with child pages. Archive children first.'
    );
  }
}
```

### User-Facing Error Messages

**Error Message Principles:**
1. Clear and specific
2. Actionable (tell user what to do)
3. No technical jargon
4. Include support option

**Examples:**
```typescript
const ERROR_MESSAGES = {
  RATE_LIMIT: {
    title: 'Analysis Taking Longer Than Expected',
    message: 'We\'re processing a large number of pages. This may take 5-10 minutes. You can close this window and we\'ll email you when it\'s done.',
    action: 'Enable email notifications',
  },
  
  PERMISSION_DENIED: {
    title: 'Missing Permissions',
    message: 'This app needs permission to read Confluence pages. Please contact your Confluence admin to grant access.',
    action: 'Contact Admin',
  },
  
  PAGE_NOT_FOUND: {
    title: 'Page Not Found',
    message: 'This page may have been deleted or you don\'t have permission to view it.',
    action: 'Refresh Dashboard',
  },
  
  GENERIC_ERROR: {
    title: 'Something Went Wrong',
    message: 'We encountered an unexpected error. Our team has been notified. Please try again in a few minutes.',
    action: 'Retry',
  },
};
```

---

## 🔐 SECURITY CONSIDERATIONS

### Data Privacy

**What data we store:**
- Page IDs (not content)
- Page metadata (title, last updated, view counts)
- Calculated scores
- User preferences

**What we DO NOT store:**
- Page content (unless necessary for analysis, then discard immediately)
- User passwords
- Sensitive business data

**Storage encryption:**
- Forge Storage API encrypts all data at rest
- No additional encryption needed

### Permission Model

**Principle of Least Privilege:**
```yaml
# Only request permissions we actually need
permissions:
  scopes:
    - read:confluence-content.all      # Read pages (necessary)
    - write:confluence-content         # Archive pages (necessary)
    - storage:app                      # Store cache (necessary)
    - email:send                       # Send digest (necessary)
    
  # DO NOT request:
    # - delete:confluence-content      # We archive, not delete
    # - admin:confluence               # Don't need admin access
    # - write:confluence-space         # Don't modify spaces
```

### Rate Limit Compliance

**Respect Atlassian API limits:**
- Default: 100 requests per minute per app
- Implement exponential backoff
- Use caching aggressively
- Batch requests when possible

```typescript
// Exponential backoff implementation
async function retryWithBackoff<T>(
  fn: () => Promise<T>,
  maxRetries: number = 3
): Promise<T> {
  let lastError: Error;
  
  for (let i = 0; i < maxRetries; i++) {
    try {
      return await fn();
    } catch (error) {
      lastError = error;
      
      if (error.status === 429) {
        // Rate limited - wait and retry
        const waitTime = Math.pow(2, i) * 1000; // 1s, 2s, 4s
        await delay(waitTime);
        continue;
      }
      
      // Other errors - don't retry
      throw error;
    }
  }
  
  throw lastError;
}
```

---

## 📖 DOCUMENTATION REQUIREMENTS

### Code Documentation

**Every function should have:**
```typescript
/**
 * Calculates the health score for a Confluence page
 * 
 * @param page - The page object containing content and metadata
 * @param metadata - Additional metadata (views, update date)
 * @returns HealthScore object with score, category, and reasoning
 * 
 * @example
 * ```typescript
 * const score = calculateHealthScore(page, metadata);
 * console.log(score.overallScore); // 67
 * console.log(score.category); // 'warning'
 * ```
 */
function calculateHealthScore(
  page: Page, 
  metadata: PageMetadata
): HealthScore {
  // Implementation
}
```

### User Documentation

**Create README.md with:**
1. What the app does (elevator pitch)
2. Installation instructions
3. Quick start guide
4. Feature overview
5. FAQ
6. Troubleshooting
7. Support contact

**Create ARCHITECTURE.md with:**
1. System design overview
2. Component responsibilities
3. Data flow diagrams
4. API integration details
5. Performance considerations

---

## 🚀 DEPLOYMENT GUIDE

### Pre-Deployment Checklist

- [ ] All tests passing
- [ ] No console errors in browser
- [ ] Manifest.yml configured correctly
- [ ] Environment variables set
- [ ] Documentation updated
- [ ] Version number incremented

### Deployment Commands

**Development Deployment:**
```bash
# Deploy to development environment
forge deploy --environment development

# Install on test Confluence instance
forge install --environment development

# View logs
forge logs --environment development
```

**Production Deployment:**
```bash
# Run tests first
npm test

# Deploy to production
forge deploy --environment production

# Promote to marketplace (after validation)
forge publish
```

### Rollback Plan

**If deployment fails:**
```bash
# List all deployments
forge deploy list

# Rollback to previous version
forge deploy rollback --version [previous-version]
```

### Monitoring

**What to monitor:**
- Error rate (< 1% of requests)
- API call volume (within rate limits)
- Performance (dashboard loads < 10s)
- User adoption (installs per week)
- User engagement (active users)

**Logging strategy:**
```typescript
// Use Forge logger
import { logger } from '@forge/api';

// Log levels
logger.debug('Detailed debugging info');
logger.info('General information');
logger.warn('Warning - something might be wrong');
logger.error('Error - something went wrong', { error });
```

---

## 🎯 MVP FEATURE PRIORITY

### Must-Have (Core MVP)

**Priority 1: Health Score Dashboard**
- Overall score calculation
- Page categorization (red/yellow/green)
- Basic stats display
- **Why critical:** This is the core value prop

**Priority 2: Stale Content Detection**
- AI-based stale page identification
- Recommendation list
- Archive action (one page at a time)
- **Why critical:** Main use case

**Priority 3: Basic Broken Link Detection**
- Count broken links per page
- List pages with most broken links
- **Why critical:** Common pain point

**Priority 4: Dashboard Refresh**
- Manual refresh button
- Loading states
- **Why critical:** User control

### Nice-to-Have (If Time Permits)

**Priority 5: Email Digest**
- Weekly summary email
- Configurable recipients
- **Why nice:** Proactive engagement

**Priority 6: Settings Page**
- Configure email preferences
- Adjust scoring sensitivity
- **Why nice:** Customization

### Cut if Behind Schedule

**Priority 7: Bulk Actions**
- Archive multiple pages at once
- **Why cut:** Can do one-at-a-time

**Priority 8: Advanced Analytics**
- Trend graphs over time
- Detailed reports
- **Why cut:** Can add post-MVP

**Priority 9: Automatic Link Fixing**
- Suggest link corrections
- **Why cut:** Complex, can add later

---

## 📋 DEVELOPMENT MILESTONES

### Week 1: Nov 13-19 (Foundation)
- [x] Forge CLI installed
- [x] Hello World app deployed
- [x] REST API tested
- [ ] Scoring algorithm prototype

### Week 2: Nov 20-26 (Core Features)
- [ ] Dashboard UI built
- [ ] Real data integration
- [ ] Stale content detection working
- [ ] Basic testing complete

### Week 3: Nov 27-Dec 2 (Polish & Launch)
- [ ] Broken link detection added
- [ ] Email digest functional (if time)
- [ ] Documentation written
- [ ] Production deployment ready

**Dec 2: LAUNCH READY ✅**

---

## 💡 TIPS FOR AI CODING AGENTS

### For Claude Code

**When writing code, prioritize:**
1. **Clarity over cleverness** - Write readable code
2. **Type safety** - Use TypeScript types everywhere
3. **Error handling** - Wrap API calls in try/catch
4. **Testing** - Write tests as you code
5. **Documentation** - Add JSDoc comments

**Common patterns to use:**
- Async/await (not callbacks)
- Array methods (map, filter, reduce)
- Destructuring for cleaner code
- Optional chaining (?.) for safety
- Nullish coalescing (??) for defaults

**Avoid:**
- Nested callbacks (callback hell)
- Mutable global state
- Tight coupling between components
- Magic numbers (use named constants)
- Overly complex abstractions

### For VS Code Copilot

**Use Copilot for:**
- Boilerplate code generation
- Type definitions
- Test case generation
- Documentation writing
- Repetitive patterns

**Don't blindly accept:**
- Security-sensitive code (review carefully)
- Performance-critical sections (verify approach)
- Error handling (ensure it's appropriate)
- API integrations (check Forge docs)

**Copilot prompt patterns:**
```typescript
// Good prompts (Copilot understands context)

// Function to calculate recency score based on days since update
// Returns 0-100 where 100 is most recent

// Test case for calculateRecencyScore with page updated yesterday

// Type definition for health score with overall score, components, category, and reasoning

// Validate that page has required fields before processing
```

---

## 🆘 TROUBLESHOOTING GUIDE

### Common Issues & Solutions

**Issue 1: "Rate limit exceeded"**
```
Solution:
- Implement exponential backoff
- Reduce batch size
- Add delays between requests
- Use caching aggressively
```

**Issue 2: "Forge deploy fails"**
```
Solution:
- Check manifest.yml syntax
- Verify all dependencies installed
- Run `forge lint`
- Check Forge CLI version (update if old)
```

**Issue 3: "Dashboard doesn't load"**
```
Solution:
- Check browser console for errors
- Verify Forge app has correct permissions
- Check if API calls are succeeding
- Review forge logs: `forge logs`
```

**Issue 4: "Scores seem incorrect"**
```
Solution:
- Add debug logging to scoring algorithm
- Verify input data is correct
- Check weight configuration
- Test with known-good pages
```

**Issue 5: "Performance too slow"**
```
Solution:
- Implement batching
- Enable caching
- Reduce API calls
- Use progressive loading
```

---

## 📞 SUPPORT & RESOURCES

### Official Documentation
- Forge Platform: https://developer.atlassian.com/platform/forge/
- Confluence REST API: https://developer.atlassian.com/cloud/confluence/rest/v2/
- Forge UI Kit: https://developer.atlassian.com/platform/forge/ui-kit/

### Community Support
- Atlassian Community: https://community.developer.atlassian.com/
- Stack Overflow: Tag `atlassian-forge`
- Forge Slack: Request invite from developer portal

### Example Apps
- Forge Samples: https://github.com/atlassian/forge-samples
- Community Apps: https://marketplace.atlassian.com/

---

## ✅ FINAL PRE-BUILD CHECKLIST

Before writing any code, confirm:

- [ ] I understand the product vision
- [ ] I know which features are MVP vs. nice-to-have
- [ ] I have Forge CLI installed and working
- [ ] I have a test Confluence instance
- [ ] I understand the folder structure
- [ ] I know which tech stack to use
- [ ] I have this spec document open for reference
- [ ] I'm ready to ask questions when stuck
- [ ] I have realistic expectations (MVP, not perfect)
- [ ] I'm committed to the Dec 2 deadline

---

## 🎬 START HERE: FIRST STEPS

**Step 1 (15 minutes):**
```bash
# Install Forge CLI
npm install -g @forge/cli

# Login to Forge
forge login

# Create new app
forge create
# Select: confluence-app
# Name: confluence-content-intelligence
```

**Step 2 (30 minutes):**
```bash
# Navigate to app directory
cd confluence-content-intelligence

# Install dependencies
npm install

# Deploy to development
forge deploy

# Install on test Confluence
forge install
```

**Step 3 (1 hour):**
- Modify `src/index.tsx` to display "Content Health Dashboard"
- Deploy changes: `forge deploy`
- Verify in Confluence

**Step 4 (Ongoing):**
- Follow week-by-week timeline
- Refer to this spec for implementation details
- Ask AI agents for help with specific code sections
- Test frequently
- Commit to Git regularly

---

## 🚀 YOU'RE READY TO BUILD

**Everything you need is in this document:**
- ✅ Architecture defined
- ✅ Tech stack specified
- ✅ Folder structure laid out
- ✅ Implementation details provided
- ✅ Testing strategy outlined
- ✅ Deployment guide included
- ✅ Timeline clarified

**Now it's time to code.**

**Remember:**
- Start simple, add complexity gradually
- Test as you build, not at the end
- Ask for help when stuck (that's what AI agents are for!)
- Focus on MVP features first
- Don't aim for perfection, aim for working
- Dec 2 is the goal, adjust features if needed

**You've got this. Let's build something amazing.** 🚀

---

**Document Version:** 1.0  
**Last Updated:** November 13, 2024  
**Next Review:** After Week 1 (Nov 19) to adjust based on progress  
**Questions?** Ask Claude Code or Copilot for clarification on any section
