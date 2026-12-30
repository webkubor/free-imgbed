import { defineConfig } from 'vitepress'

export default defineConfig({
  lang: 'zh-CN',
  title: 'free-imgbed',
  description: '开箱即用的 GitHub 免费图床：一个仓库就是一台图床',
  head: [['link', { rel: 'icon', type: 'image/svg+xml', href: 'https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@main/projects/free-imgbed/mark-v3.svg' }]],
  sitemap: { hostname: 'https://imgbed.webkubor.online' },
  transformPageData(pageData) {
    const path = pageData.relativePath.replace(/(^|\/)index\.md$/, '$1').replace(/\.md$/, '.html')
    pageData.frontmatter.head ??= []
    pageData.frontmatter.head.push(['link', { rel: 'canonical', href: `https://imgbed.webkubor.online/${path}` }])
  },
  themeConfig: {
    logo: 'https://cdn.jsdelivr.net/gh/webkubor/free-imgbed@main/projects/free-imgbed/mark-v3.svg',
    siteTitle: 'free-imgbed',
    nav: [
      { text: '指南', link: '/guide/getting-started' },
      { text: '图标包', items: [{ text: '社交平台', link: '/guide/social-icons' }, { text: '银行', link: '/guide/bank-icons' }] },
      { text: '模板', link: '/guide/templates' },
      { text: '现役标识预览', link: '/design/logo-review.html' },
      { text: 'GitHub', link: 'https://github.com/webkubor/free-imgbed' }
    ],
    sidebar: [
      {
        text: '上手',
        items: [
          { text: '快速开始', link: '/guide/getting-started' },
          { text: '图片命名与链接', link: '/guide/naming-and-links' },
          { text: '查看与管理图片', link: '/guide/browsing' },
          { text: '项目 logo 墙', link: '/guide/logo-gallery' },
          { text: '社交平台图标包', link: '/guide/social-icons' },
          { text: '银行徽标', link: '/guide/bank-icons' },
          { text: '现役标识预览', link: '/design/logo-review.html' },
        ]
      },
      {
        text: '进阶',
        items: [
          { text: '全局 CLI（imgbed）', link: '/guide/cli' },
          { text: '压缩管线与透明度', link: '/guide/compression' },
          { text: '目录约定', link: '/guide/structure' },
          { text: '自定义域名绑定', link: '/guide/custom-domain' },
          { text: '国内 R2 镜像', link: '/guide/r2-mirror' }
        ]
      },
      {
        text: '其他',
        items: [
          { text: 'AI Agent 接入', link: '/guide/ai-agents' },
          { text: 'CI 与红线', link: '/guide/ci' },
          { text: '引用模板', link: '/guide/templates' }
        ]
      }
    ],
    socialLinks: [{ icon: 'github', link: 'https://github.com/webkubor/free-imgbed' }],
    footer: { message: '<a href="https://webkubor.online/feedback?project=free-imgbed">反馈</a>' },
    outline: { level: [2, 3], label: '本页目录' },
    docFooter: { prev: '上一篇', next: '下一篇' },
    lastUpdated: { text: '最后更新' },
    returnToTopLabel: '回到顶部',
    sidebarMenuLabel: '菜单'
  }
})
