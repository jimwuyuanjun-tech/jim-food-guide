# 吉姆美食收藏夹 · 独立静态版

单页静态收藏夹，无后端、无数据库、无构建步骤。地图库（Leaflet）和全部图片已打包在 `assets/` 内，
仅地图瓦片与导航跳转走高德在线公开服务，不需要申请 Key。

## 目录结构

```
jim-food-guide/
├── index.html              # 入口，店铺数据在文件顶部 DATA 数组，按现有格式追加对象即可
└── assets/
    ├── vendor/leaflet.js   # 地图库本地副本
    ├── vendor/leaflet.css
    ├── icons/              # 六级评级老虎图标 + favicon
    ├── shops/              # 门店门面图（没有门面图的店不引用）
    ├── logo-jim.png        # 品牌横版 Logo
    ├── favicon.png
    └── cover.jpg           # 微信/社交分享封面 1200×630
```

## 部署

把整个 `jim-food-guide` 目录原样上传到任意静态托管即可，例如 Cloudflare Pages、Vercel、Netlify、
GitHub Pages，或国内对象存储 + CDN。入口文件保持 `index.html`，不需要路由或服务端。

## 分享卡片（重要）

部署到你自己的域名后，在包根目录运行一次脚本，把封面改成绝对地址：

```
python3 set_domain.py 你的域名
# 例如 python3 set_domain.py jim.example.com
```

它会把 `index.html` 里的 `og:image` 和 `twitter:image` 替换成 `https://你的域名/assets/cover.jpg`。
不想用脚本，手动改这两处也行。脱离豆包托管后，分享卡片的标题、封面和站点图标由你自己的
站点元信息和托管设置决定，不再显示平台助手身份。

## 数据与维护

- 新增店铺：在 `index.html` 顶部 `DATA` 数组里复制一条现有记录，改 `name / area / rating / addr /
  coord（纬度, 经度）/ dishes / review`；有门面图就把图片放进 `assets/shops/` 并在对象里加 `photo` 字段。
- 评级取值：神の食物、夯、顶级、人上人、NPC、拉完了。
- 坐标为高德火星坐标，与腾讯地图、微信 openLocation 基本兼容。
