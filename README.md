# 调研报告库

一个纯静态的个人调研报告站点。首页是报告列表，每篇报告是独立的单文件 HTML，双击就能看，不依赖任何外部 CDN、字体服务或后端接口。

- 首页：`index.html`
- 报告：`reports/*.html`
- 数据清单：`data/reports.json`（改这里，首页自动更新）
- 样式与脚本：`assets/`

---

## 一、本地预览

直接双击 `index.html` 即可，浏览器用 `file://` 打开也能正常工作。

清单之所以写成 `assets/reports.js` 而不是 `reports.json`，就是为了绕开 `file://` 下 `fetch()` 被浏览器拦截的问题。`reports.js` 由脚本从 `data/reports.json` 生成，不要手改。

想在本地起个服务（更接近线上环境）：

```bash
cd site
python3 -m http.server 8000
# 打开 http://localhost:8000
```

---

## 二、新增一份报告（三步）

**1. 把 HTML 放进 `reports/`**

文件名用英文短横线命名，例如 `reports/vector-db-benchmark.html`。报告本身建议是自包含的单文件（样式内联），这样它单独发给别人也能打开。

**2. 在 `data/reports.json` 的 `reports` 数组里加一条**

```json
{
  "id": "vector-db-benchmark",
  "title": "向量数据库选型对比",
  "subtitle": "召回率、延迟与成本",
  "summary": "一句话摘要，会显示在卡片上，建议 60–90 字。",
  "date": "2026-12-05",
  "tags": ["基础设施", "对比"],
  "file": "reports/vector-db-benchmark.html",
  "badge": "可视化",
  "featured": false
}
```

字段说明：

| 字段 | 必填 | 说明 |
|---|---|---|
| `id` | 建议 | 唯一标识，缺省时取文件名 |
| `title` | 是 | 卡片标题 |
| `subtitle` | 否 | 标题下的副标题，灰色小字 |
| `summary` | 是 | 卡片摘要，最多显示 3 行（首篇大卡 6 行） |
| `date` | 是 | `YYYY-MM-DD`，列表按它倒序排 |
| `tags` | 是 | 字符串数组，会自动汇总成顶部筛选条 |
| `file` | 是 | 相对站点根目录的路径 |
| `badge` | 否 | 日期旁的小标签，如「可视化」「长文」 |
| `featured` | 否 | `true` 时用横向大卡展示；不填则最新一篇自动当大卡 |

**3. 重新生成清单**

```bash
python3 build_manifest.py          # 生成 assets/reports.js
python3 build_manifest.py --scan   # 顺便检查：漏登记的文件 / 登记了但文件不存在
```

刷新首页，新卡片就出现了。页面结构、样式、脚本都不用动。

> 也可以只做第 1 步和第 3 步：`--scan` 会把 `reports/` 下没登记的 HTML 列出来（带 `<title>`），提示你补条目，避免漏挂。

---

## 三、部署到公网

站点是纯静态的，没有构建步骤，也不需要 Node 环境。下面两种方式任选其一，都需要**你自己的账号**，我不代替你注册或提交。

### 方式 A：GitHub Pages（免费，适合长期放）

1. 登录 GitHub，新建一个仓库，例如 `research-notes`（Public 或 Private 都可以，Private 需要 Pro 才能开 Pages）。
2. 把 `site/` 目录**里面的内容**上传到仓库根目录。上传后仓库根目录应该直接能看到 `index.html`、`assets/`、`reports/`、`data/`，而不是多套一层 `site/`。
   - 网页上传：仓库页 → Add file → Upload files → 把 `site/` 里的文件和文件夹拖进去 → Commit。
   - 或用命令行：
     ```bash
     cd site
     git init
     git add .
     git commit -m "init: research notes"
     git branch -M main
     git remote add origin https://github.com/<你的用户名>/research-notes.git
     git push -u origin main
     ```
3. 仓库 → Settings → Pages → Build and deployment：
   - Source 选 **Deploy from a branch**
   - Branch 选 `main`，目录选 `/ (root)` → Save
4. 等 1–2 分钟，访问 `https://<你的用户名>.github.io/research-notes/`。

仓库里已经放了 `.nojekyll` 空文件，用来关掉 Jekyll 处理，避免文件名或目录被意外忽略，不用删。

### 方式 B：Vercel（免费额度，部署最快）

1. 登录 [vercel.com](https://vercel.com)，用 GitHub 账号登录最省事。
2. 两种导入方式：
   - **连仓库**：Add New → Project → 选中刚才的 GitHub 仓库 → Framework Preset 选 **Other**，Build Command 留空，Output Directory 留空或填 `.` → Deploy。
   - **拖拽**：把 `site/` 文件夹（或解压后的 zip 目录）直接拖到 Vercel 的部署区，它会自动识别为静态站点。
3. 部署完成后拿到 `https://<项目名>.vercel.app` 的地址。

Vercel 不需要额外配置文件；如果以后要加自定义响应头，再加 `vercel.json`。

### 自定义域名（可选，两种方式通用）

1. 先在自己的域名服务商处买好域名（这一步需要你自己操作和付费）。
2. **GitHub Pages**：仓库 Settings → Pages → Custom domain 填入域名 → Save；然后到域名服务商加解析：
   - 根域名 `example.com`：加 4 条 A 记录指向 `185.199.108.153`、`185.199.109.153`、`185.199.110.153`、`185.199.111.153`
   - 子域名 `notes.example.com`：加一条 CNAME 指向 `<你的用户名>.github.io`
   - 勾选 Enforce HTTPS（证书自动签发，通常几分钟到几小时生效）
3. **Vercel**：项目 → Settings → Domains → 添加域名，按提示在域名服务商处配置 A / CNAME 记录，Vercel 会自动签发证书。

### 上传哪些文件

只需要 `site/` 目录下的这些（`README.md`、`build_manifest.py` 可以不传，不影响访问）：

```
index.html
.nojekyll
assets/style.css
assets/reports.js
data/reports.json
reports/jev-decision-models.html
```

---

## 四、目录结构

```
site/
├── index.html                    首页（列表、搜索、标签筛选）
├── .nojekyll                     GitHub Pages 用，关掉 Jekyll
├── README.md                     本文件
├── build_manifest.py             由 data/reports.json 生成 assets/reports.js
├── data/
│   └── reports.json              报告清单（唯一需要手改的数据文件）
├── assets/
│   ├── style.css                 站点样式
│   └── reports.js                自动生成，勿手改
└── reports/
    └── jev-decision-models.html  Jev 类决策模型技术调研（原样挂载）
```

---

## 五、几点说明

- **报告页是原样挂载的**，没有改写或删减正文。报告自带的左侧导航、滚动进度条、图表都保留。
- **无外部依赖**：字体走系统字体栈（优先 Noto Serif SC / 苹方），图表是内联 SVG，断网也能完整显示。
- **响应式**：≥720px 多列网格，手机单列；首篇用横向大卡，报告少的时候首页不会显得空。
- **搜索与筛选**是纯前端实现，数据来自 `assets/reports.js`，新增报告后记得重跑 `build_manifest.py`，否则首页看不到。
- 报告里如果引用了图片等外部资源，请一并放进 `reports/` 下的同名子目录，保持单文件自包含更省事。
