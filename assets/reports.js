/* 自动生成，请勿手改。改 data/reports.json 后运行 build_manifest.py */
window.SITE_DATA = {
  "site": {
    "title": "调研报告库",
    "tagline": "把零散的技术调研收进一个地方：每篇都标注证据来源，冲突的数字并列保留。",
    "owner": "个人站点",
    "updated": "2026-12-01"
  },
  "reports": [
    {
      "id": "html-structure-signature",
      "title": "网页结构签名与相似度",
      "subtitle": "从 raw HTML 到可比较的指纹",
      "summary": "给定一个网页的原始 HTML，怎么算出一串能代表「结构」的签名，再用它衡量两个页面像不像：先讲清结构相似与内容相似的区别与六个典型场景，再拆预处理与归一化（class 随机化、SPA、动态属性），然后逐个讲 shingling+Jaccard、MinHash/LSH、SimHash、Merkle 子树指纹、路径序列、树编辑距离与 pq-gram、结构特征向量、树核、DOM 表示学习九类方法的原理、复杂度与失效条件，最后给出可运行实现、阈值定法与五个常见翻车案例。",
      "date": "2026-12-01",
      "tags": [
        "网页结构",
        "相似度",
        "去重",
        "签名算法"
      ],
      "file": "reports/html-structure-signature.html",
      "badge": "可视化",
      "featured": true
    },
    {
      "id": "jev-decision-models",
      "title": "Jev 类决策模型技术调研",
      "subtitle": "从接口契约到训练流水线",
      "summary": "拆解 Jev 及 VideoJev、Qwen-Audio-Jev、JEV-27B-VL、Lev 等衍生工作：为什么把“写答案”换成“给候选打分”、隐式状态 h* 取在哪、三类原语怎么一步步算出概率、底座与决策头怎么搭、训练数据与软标签怎么造、校准为什么最脆弱。",
      "date": "2026-12-01",
      "tags": [
        "决策模型",
        "模型架构",
        "训练方法",
        "校准"
      ],
      "file": "reports/jev-decision-models.html",
      "badge": "可视化",
      "featured": true
    }
  ]
};
