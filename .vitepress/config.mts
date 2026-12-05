import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { defineConfig } from 'vitepress'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const REPO_ROOT = path.resolve(__dirname, '..')

const SEARCH_ROOTS = [
  '00-governance',
  '01-raw-sources',
  '02-curated-knowledge',
  '03-reusable-assets'
]

/**
 * Scan content Markdown files once at config startup so [[WikiLinks]]
 * resolve seamlessly to VitePress routes without breaking MDFree syntax.
 */
function buildSlugMap(): Map<string, string> {
  const slugMap = new Map<string, string>()

  function walk(dir: string) {
    if (!fs.existsSync(dir)) return
    for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
      if (entry.name.startsWith('.') || entry.name === 'node_modules') continue
      const fullPath = path.join(dir, entry.name)
      if (entry.isDirectory()) {
        walk(fullPath)
      } else if (entry.isFile() && entry.name.endsWith('.md')) {
        const rel = path.relative(REPO_ROOT, fullPath).replace(/\\/g, '/')
        const url = '/' + rel.replace(/\.md$/, '')
        if (entry.name === 'SKILL.md') {
          const parentName = path.basename(path.dirname(fullPath))
          slugMap.set(`skill-${parentName}`, url)
        } else if (entry.name !== 'README.md') {
          const slug = entry.name.replace(/\.md$/, '')
          slugMap.set(slug, url)
        }
      }
    }
  }

  for (const root of SEARCH_ROOTS) {
    walk(path.join(REPO_ROOT, root))
  }
  return slugMap
}

const SLUG_MAP = buildSlugMap()

function rewriteWikiLinksOutsideCode(src: string): string {
  const lines = src.split('\n')
  let inFence = false
  return lines
    .map((line) => {
      if (/^\s*```/.test(line)) {
        inFence = !inFence
        return line
      }
      if (inFence) return line

      // Preserve inline code spans while rewriting [[slug]] and [[slug|alias]]
      const parts = line.split(/(`[^`]*`)/g)
      return parts
        .map((part, idx) => {
          if (idx % 2 === 1) return part
          return part.replace(/\[\[([^\]|#]+)(?:#([^\]|]+))?(?:\|([^\]]+))?\]\]/g, (_m, target, anchor, alias) => {
            const cleanTarget = String(target).trim()
            const baseUrl = SLUG_MAP.get(cleanTarget)
            const label = (alias ? String(alias) : cleanTarget).trim()
            if (!baseUrl) return label
            const href = anchor ? `${baseUrl}#${String(anchor).trim()}` : baseUrl
            return `[${label}](${href})`
          })
        })
        .join('')
    })
    .join('\n')
}

export default defineConfig({
  title: 'AIBestPractices-BrainExt',
  description: 'Dual-consumer (Human + AI) knowledge base for Antigravity, Claude Code, Codex, Grok, NotebookLM & frontier LLMs',
  lang: 'zh-CN',
  cleanUrls: true,
  rewrites: {
    'README.md': 'index.md'
  },
  srcExclude: [
    '04-ai-data/**',
    '**/README-AI.md',
    '00-governance/templates/**',
    'node_modules/**'
  ],
  ignoreDeadLinks: [
    /LICENSE$/,
    /04-ai-data\/README-AI/,
    /templates\/.*-template/
  ],
  markdown: {
    // Optional: install `markdown-it-mathjax3` and set `math: true` for LaTeX math rendering
    config(md) {
      const origParse = md.parse.bind(md)
      md.parse = (src: string, env: any) => {
        return origParse(rewriteWikiLinksOutsideCode(src), env)
      }
    }
  },
  themeConfig: {
    search: {
      provider: 'local'
    },
    nav: [
      { text: '首页', link: '/' },
      { text: '路由矩阵', link: '/02-curated-knowledge/01-routing-matrix/tool-task-routing-matrix' },
      { text: '五大工具', link: '/02-curated-knowledge/02-tools/antigravity/antigravity-overview-and-setup' },
      { text: '六大工作域', link: '/02-curated-knowledge/04-domain-playbooks/software-engineering/playbook-software-engineering' },
      { text: '可执行资产', link: '/03-reusable-assets/README' },
      { text: '治理层', link: '/00-governance/constitution' }
    ],
    sidebar: [
      {
        text: '00 治理层 (Governance)',
        collapsed: true,
        items: [
          { text: '治理总览', link: '/00-governance/README' },
          { text: '知识库宪章', link: '/00-governance/constitution' },
          { text: '知识库完整规划（v1.0–v2.1）', link: '/00-governance/kb-architecture-plan' },
          { text: '入库与精炼 SOP', link: '/00-governance/sops/sop-intake-and-curation' },
          { text: '废弃与巡检 SOP', link: '/00-governance/sops/sop-deprecation-and-review' },
          { text: '公开发布检查 SOP', link: '/00-governance/sops/sop-public-release-checklist' }
        ]
      },
      {
        text: '01 原始数据层 (Raw Sources)',
        collapsed: true,
        items: [
          { text: '原始数据层说明', link: '/01-raw-sources/README' },
          { text: 'Anthropic 官方指南指针', link: '/01-raw-sources/official-guides/anthropic/raw-anthropic-claude-code-guide' },
          { text: 'OpenAI Codex & Reasoning 指南', link: '/01-raw-sources/official-guides/openai/raw-openai-codex-and-reasoning-guide' },
          { text: 'Google Antigravity / Gemini / NotebookLM', link: '/01-raw-sources/official-guides/google/raw-google-antigravity-and-gemini-guide' },
          { text: 'xAI Grok 官方指南指针', link: '/01-raw-sources/official-guides/xai/raw-xai-grok-guide' },
          { text: '前沿大模型必读论文卡', link: '/01-raw-sources/papers-and-reports/frontier-llms/raw-frontier-llm-reading-list' },
          { text: '具身智能与世界模型论文卡', link: '/01-raw-sources/papers-and-reports/embodied-and-world-models/raw-embodied-world-models-reading-list' },
          { text: 'AI 芯片与系统论文卡', link: '/01-raw-sources/papers-and-reports/chip-and-ai-systems/raw-chip-ai-systems-reading-list' }
        ]
      },
      {
        text: '01 Antigravity 官方文档库 (official-docs)',
        collapsed: true,
        items: [
          { text: '官方文档库总览与筛选记录', link: '/01-raw-sources/official-guides/antigravity/official-docs/README' },
          { text: '平台形态选型与模型策略', link: '/01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-platform-and-models' },
          { text: '工程基石：提示、上下文与验证护栏', link: '/01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-learn-foundations' },
          { text: 'CLI 最佳实践、模式与无头自动化', link: '/01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-cli-best-practices' },
          { text: 'App 核心工作流：@、Artifacts 与审阅', link: '/01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-app-core-workflows' },
          { text: '斜杠命令、深度推理与多智能体编排', link: '/01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-orchestration-commands' },
          { text: '定制发现、Rules、Skills 与 Subagents', link: '/01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-customization-rules-skills' },
          { text: 'Hooks、MCP / MCP Apps、Plugins 与 Sidecars', link: '/01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-hooks-mcp-plugins' },
          { text: 'Agent 权限治理与 OS 原生终端沙箱', link: '/01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-permissions-and-sandbox' },
          { text: '浏览器自动化验证与 IDE 扩展生态', link: '/01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-browser-and-ide' },
          { text: 'Remote Agents、Remote Control 与 SSH', link: '/01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-remote-and-ssh' },
          { text: 'Python SDK 编程式 Agent 与本地模型', link: '/01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-python-sdk' },
          { text: '从 Claude Code / Codex / Cursor 迁移', link: '/01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-migration-guides' }
        ]
      },
      {
        text: '02 路由矩阵与工具深潜',
        items: [
          { text: '工具 × 任务路由矩阵', link: '/02-curated-knowledge/01-routing-matrix/tool-task-routing-matrix' },
          { text: '模型能力对比矩阵', link: '/02-curated-knowledge/01-routing-matrix/model-capability-matrix' },
          { text: '多工具黄金组合拳', link: '/02-curated-knowledge/01-routing-matrix/multi-tool-combo-patterns' },
          { text: 'Antigravity 概览与配置', link: '/02-curated-knowledge/02-tools/antigravity/antigravity-overview-and-setup' },
          { text: 'Antigravity 杀手工作流', link: '/02-curated-knowledge/02-tools/antigravity/antigravity-killer-workflows' },
          { text: 'Antigravity 芯片与 AI 科研实践', link: '/02-curated-knowledge/02-tools/antigravity/antigravity-chip-ai-research-guide' },
          { text: 'Antigravity 中大项目上下文治理', link: '/02-curated-knowledge/02-tools/antigravity/antigravity-large-codebase-context-guide' },
          { text: 'Antigravity 避坑指南', link: '/02-curated-knowledge/02-tools/antigravity/antigravity-pitfalls' },
          { text: 'Claude Code 概览（主力编码）', link: '/02-curated-knowledge/02-tools/claude-code/claude-code-overview-and-setup' },
          { text: 'Claude Code 杀手工作流', link: '/02-curated-knowledge/02-tools/claude-code/claude-code-killer-workflows' },
          { text: 'Claude Code 避坑指南', link: '/02-curated-knowledge/02-tools/claude-code/claude-code-pitfalls' },
          { text: 'Codex 概览与沙箱配置', link: '/02-curated-knowledge/02-tools/codex/codex-overview-and-setup' },
          { text: 'Codex 异步与审计流', link: '/02-curated-knowledge/02-tools/codex/codex-killer-workflows' },
          { text: 'Codex 避坑指南', link: '/02-curated-knowledge/02-tools/codex/codex-pitfalls' },
          { text: 'Grok 实时情报与 DeepSearch', link: '/02-curated-knowledge/02-tools/grok/grok-overview-and-workflows' },
          { text: 'Grok 避坑指南', link: '/02-curated-knowledge/02-tools/grok/grok-pitfalls' },
          { text: 'NotebookLM 零幻觉伴学', link: '/02-curated-knowledge/02-tools/notebooklm/notebooklm-overview-and-workflows' },
          { text: 'NotebookLM 避坑指南', link: '/02-curated-knowledge/02-tools/notebooklm/notebooklm-pitfalls' }
        ]
      },
      {
        text: '02 前沿模型调优心法',
        collapsed: true,
        items: [
          { text: 'Claude 系列最佳实践', link: '/02-curated-knowledge/03-models/claude/model-claude-best-practices' },
          { text: 'GPT & Codex 推理模型实践', link: '/02-curated-knowledge/03-models/gpt-and-codex/model-gpt-codex-best-practices' },
          { text: 'Gemini 系列最佳实践', link: '/02-curated-knowledge/03-models/gemini/model-gemini-best-practices' },
          { text: 'Grok 系列最佳实践', link: '/02-curated-knowledge/03-models/grok/model-grok-best-practices' },
          { text: '开源权重模型（DeepSeek/Qwen）', link: '/02-curated-knowledge/03-models/open-weights/model-open-weights-best-practices' }
        ]
      },
      {
        text: '02 六大工作域 Playbooks',
        items: [
          { text: '1. 软件研发 / 工程编码', link: '/02-curated-knowledge/04-domain-playbooks/software-engineering/playbook-software-engineering' },
          { text: '2. 科技论文学习', link: '/02-curated-knowledge/04-domain-playbooks/paper-learning/playbook-paper-learning' },
          { text: '3. 科学研究（芯片 & AI）', link: '/02-curated-knowledge/04-domain-playbooks/scientific-research/playbook-scientific-research' },
          { text: '4. 产品设计', link: '/02-curated-knowledge/04-domain-playbooks/product-design/playbook-product-design' },
          { text: '5. 深度调研写作', link: '/02-curated-knowledge/04-domain-playbooks/research-and-writing/playbook-research-and-writing' },
          { text: '6. 数据分析', link: '/02-curated-knowledge/04-domain-playbooks/data-analysis/playbook-data-analysis' }
        ]
      },
      {
        text: '02 实战战例与废弃归档',
        collapsed: true,
        items: [
          { text: '战例：跨模型代码审计', link: '/02-curated-knowledge/05-case-studies/case-cross-model-code-review' },
          { text: '战例：世界模型论文集群精读', link: '/02-curated-knowledge/05-case-studies/case-multi-paper-world-model-synthesis' },
          { text: '已废弃：手动 CoT 提示推理模型', link: '/02-curated-knowledge/99-deprecated/deprecated-manual-cot-for-reasoning-models' }
        ]
      },
      {
        text: '03 可执行资产层 (Assets)',
        collapsed: true,
        items: [
          { text: '资产层总览', link: '/03-reusable-assets/README' },
          { text: 'Skill: 知识库管家', link: '/03-reusable-assets/skills/kb-steward/SKILL' },
          { text: 'Skill: 四阶论文精读', link: '/03-reusable-assets/skills/paper-deep-dive/SKILL' },
          { text: '模板：工程编码 AGENTS.md', link: '/03-reusable-assets/project-configs/template-coding-agents-md' },
          { text: '模板：科研项目 AGENTS.md', link: '/03-reusable-assets/project-configs/template-research-agents-md' },
          { text: '模板：深度写作 AGENTS.md', link: '/03-reusable-assets/project-configs/template-writing-agents-md' }
        ]
      }
    ]
  }
})
