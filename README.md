# 阿姆書坊 · 《霧海唯一玩家》公開閱讀版

靜態閱讀網站（GitHub Pages），連結固定。閱讀進度、書籤、讚與閱讀次數只記錄在讀者自己的瀏覽器（本機計數）。

## 更新流程
1. 新章節寫入 `~/workspace/novel-yongye/chapters/chNN.md`（插畫放 `illustrations/chNN-*.webp`）
2. 在本目錄執行 `python3 build.py` 重新生成 `data.js`（自動掃描全部章節、壓縮插畫內嵌）
3. 把 `index.html`、`data.js`、`README.md`、`build.py`、`.github/workflows/pages.yml` push 到本倉庫 main 分支
4. GitHub Actions 自動部署 Pages，約 1 分鐘後公開連結即為最新章節

小說與插畫為原創內容。
