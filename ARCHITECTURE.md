# 🏗️ OpenClaw AI OS - Technical Architecture

## 📦 **Core Infrastructure**

### **VPS Specifications**
```yaml
Provider: Hostinger KVM
Location: Unknown
CPU: 1 vCPU
RAM: 4GB
Storage: 50GB SSD
Cost: ~$10/month
External Port: 59517 (Docker-mapped to gateway port 18789)
Container: openclaw-g7vw-openclaw-1
OS: Linux 6.8.0-110-generic (x64)
```

### **Docker Deployment**
```dockerfile
# Single container running all 33+ workspaces
docker run -d \
  --name openclaw-g7vw-openclaw-1 \
  -v /data/.openclaw:/data/.openclaw \
  -p 59517:18789 \
  openclaw/openclaw:latest
```

---

## 🏢 **Multi-Tenancy Model**

### **Workspace Isolation**
```
/data/.openclaw/agents/
├── masum_workspace/
│   ├── MEMORY.md
│   ├── USER.md
│   ├── IDENTITY.md
│   ├── SOUL.md
│   └── sessions/
├── omkar_workspace/
├── raghu_workspace/
├── anupam_workspace/
└── ... (33+ total)
```

### **Routing Mechanism**
```json
// openclaw.json binding example
{
  "agents": {
    "raghu_workspace": {
      "bindings": {
        "discord": {
          "channelId": "CHANNEL_ID_FOR_#raghu-claw"
        }
      }
    }
  }
}
```

**Flow:** Discord message → Channel ID lookup → Route to bound workspace → Process with workspace-specific memory

### **Isolation Guarantees**
1. **Filesystem Separation:** Each workspace has own directory
2. **Memory Isolation:** Separate MEMORY.md files
3. **Session Isolation:** No cross-workspace context mixing
4. **Cost Tracking:** Individual usage metrics
5. **Model Preferences:** Can customize per workspace

---

## 🔌 **Discord Integration**

### **Channel-Based Routing**
```
Discord Server: Livio Internal
├── #raghu-claw → raghu_workspace
├── #masum-claw → masum_workspace
├── #omkar-claw → omkar_workspace
├── #anupam-claw → anupam_workspace
└── ... (33+ channels)
```

### **Auto-Reactor System**
```python
# /data/.openclaw/guardian/discord_reactor.py
# Runs every 5 minutes, scans 3 channels per cycle
# Adds contextual reactions based on message content:
# - "error" → 🛑
# - "done" → ✅
# - "livio" → custom emoji
# Zero AI token cost - pure Discord API
```

### **Custom Emojis Uploaded**
| Emoji | ID | Usage |
|-------|----|-------|
| livio_bot | 1503347772122726430 | Bot messages |
| livio_check | 1503347900032356382 | Task completion |
| livio_fire | 1503347902376972319 | High energy |
| livio_wave | 1503347964687683655 | Greetings |
| livio_think | 1503347968059637810 | Thinking/deep work |
| livio_build | 1503347970697859244 | Building/deployment |
| livio_docs | 1503347972849799299 | Documentation |

**Discord Guild ID:** `1496827600302112898`  
**Bot ID:** `1496825818008125510`

---

## 🧠 **AI Model Stack**

### **Model Configuration**
```yaml
# OpenClaw agent defaults
agents:
  defaults:
    model: openrouter/z-ai/glm-5.1  # Primary for employees
    fallbacks:
      - openrouter/deepseek/deepseek-v3.2
      - openrouter/google/gemini-2.5-flash-lite
```

### **Cost-Optimized Routing**
```
Admin Session (Main Cost Driver):
  Before: GLM-5.1 (~$0.80/M input + $3.00/M output)
  After: DeepSeek V3.2 (~$0.15/M input + $0.60/M output)
  Savings: 5x cheaper

Employee Sessions:
  Primary: GLM-5.1 (consistent experience)
  Fallback: DeepSeek V3.2 (if GLM unavailable)
  Heartbeats: Gemini 2.5 Flash Lite (every 720min)
```

### **Brain Routing (Removed)**
- **Before:** Silent model switching based on query complexity
- **After:** Explicit model selection only
- **Reason:** Added latency, unpredictable costs
- **Date Removed:** May 1, 2026 from all 34 workspaces

---

## 💰 **Cost Management System**

### **Guardian Loop Architecture**
```bash
# /data/.openclaw/guardian/run-loop.sh
# Runs every 5 minutes
monitor → alert_dispatcher → command_listener → daily_spend_tracker
```

### **Six Cost Optimization Fixes**
1. **Smart Auto-Compaction**
   - Threshold: >300KB session size
   - Action: Compact context, preserve memory

2. **Context Window Limit**
   - Threshold: 300KB
   - Action: Prevent unbounded growth

3. **Idle Session Pause**
   - Threshold: 720min inactivity
   - Action: Suspend token burning

4. **Admin Cost Separation**
   - Admin: DeepSeek V3.2 (cheap)
   - Employees: GLM-5.1 (consistent)

5. **Session Health Monitoring**
   - Real-time dashboard
   - Color coding: Green/Yellow/Red

6. **Daily Spend Caps**
   - Limit: $2/day per employee
   - Action: Auto-pause overspenders

### **Real Results**
```
Total Loaded: $100 ($50 × 2)
Total Spent: $66.01
Remaining: $33.99
Breakdown:
  - Employees: $8.20 (12%)
  - Admin/Dev: $57.81 (88%)
Monthly Projection: ~$22.59
vs ChatGPT Team: $960 savings/month
```

---

## 📊 **Monitoring & Dashboards**

### **Livio Leaderboard**
```python
# /data/.openclaw/leaderboard/generate_feed.py
# Generates feed.json in 0.2 seconds
{
  "top5": [
    {"name": "Raghu", "badge": "🚀 Pioneer", "messages": 1429},
    {"name": "Shivakumar", "badge": "⚡ Voltage", "messages": 987},
    # ...
  ],
  "stats": {
    "active_users": 32,
    "total_messages": 8456,
    "projects_shipped": 3,
    "monthly_cost": 22.59,
    "savings_vs_chatgpt": 937.41
  }
}
```

### **HR Dashboard**
- Employee breakdown by department
- Usage analytics
- Cost attribution
- Export to PDF (jsPDF + autotable)

### **System Health Dashboard**
```
Session Health (last check):
  ✅ Green: 17 workspaces
  ⚠️ Yellow: 22 workspaces  
  🔴 Red: 0 workspaces
Fixer Effectiveness: 87% (skips only tiny files)
Last Scan: 5 minutes ago
Loop Status: LIVE
```

---

## 🛡️ **Security & Isolation**

### **Zero Data Leakage**
- No workspace can access another's files
- Memory entries scoped to workspace
- Discord messages route exclusively
- Cost tracking per workspace

### **Approval System**
- Command allowlists per workspace
- Elevated permissions require approval
- Destructive operations flagged
- Audit trail maintained

### **Secret Management**
- API keys in .env files
- Discord tokens per binding
- No hardcoded secrets
- Environment variable injection

---

## 🔄 **Automation Systems**

### **Skill Integration**
```
Skills deployed to automation team:
├── autodesk-revit/
├── copilot-for-revit/
└── Custom Revit workflows

Pending: REVIT_MCP_URL per user
```

### **Code-First Approach**
- No slash commands for power users
- Direct file manipulation
- Project tree generation
- Auto-analysis of uploads

### **Playbook System**
```
Two playbooks:
1. OPENCLAW_PLAYBOOK - New projects
2. EXISTING_PROJECT_PLAYBOOK - Imported projects

Standardized across 33 workspaces
Auto-detects empty USER.md → setup wizard
```

---

## 🚀 **Performance Metrics**

### **Resource Usage**
```
Single Container (33+ workspaces):
  CPU: 15-40% average
  RAM: 2.1/4GB (52%)
  Disk: 8.2/50GB (16%)
  Network: Minimal
```

### **Response Times**
- Discord message → response: 1-3 seconds
- Leaderboard generation: 0.2 seconds
- Session compaction: < 1 second
- Cost check: Real-time

### **Scalability Proof**
```
Current Load: 33 workspaces
Theoretical Max: 50+ (based on resource headroom)
Bottleneck: RAM (4GB total)
Upgrade Path: 8GB RAM → 100+ workspaces
```

---

## 📈 **Lessons Learned**

### **What Worked**
1. **Single-container multi-tenancy** - Surprisingly robust
2. **Discord channel binding** - Elegant routing solution
3. **Cost caps** - Prevented runaway spending
4. **Auto-reactions** - Zero-token engagement
5. **Playbook standardization** - Reduced support load

### **Challenges Solved**
1. **Context bloat** → Smart compaction
2. **Cost spikes** → Daily caps + alerts
3. **Isolation concerns** → Filesystem separation
4. **Model costs** → Admin/employee separation
5. **Monitoring gaps** → Comprehensive dashboards

### **Anti-Patterns Avoided**
1. **No silent model switching** (removed brain routing)
2. **No shared context** between workspaces
3. **No hard budget limits** without alerts
4. **No manual intervention** for common fixes

---

## 🔮 **Architecture Evolution**

### **Current State**
- Single OpenClaw container
- 33+ isolated workspaces
- Discord integration
- Comprehensive monitoring

### **Future Vision**
1. **Hermes Agent migration** (research underway)
2. **Scale to 100+ users**
3. **Multi-VPS deployment**
4. **Kubernetes orchestration**
5. **Open-source multi-tenancy layer**

### **Technical Debt**
1. Port 8090 blocked (Hostinger firewall)
2. Fixer effectiveness improvements
3. Hard daily budget caps implementation
4. Better session recovery

---

## 🎯 **Key Innovations**

1. **Enterprise multi-tenancy** in open-source AI agent
2. **97.6% cost reduction** vs commercial alternatives
3. **Zero-config workspace isolation**
4. **Production-grade monitoring** on minimal infrastructure
5. **Discord-native workflow** for distributed teams

> **This architecture proves that enterprise AI can be both powerful and affordable when designed with isolation, monitoring, and cost optimization as first principles.**