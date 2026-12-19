# 变更说明文档（CHANGELOG）

> 格式参考 Keep a Changelog；本文件记录 FengchongAgent 各里程碑变更。

## [v1.1] · 2026-12-17 「Python 工具链 + CLI 插件」

今天推送的一稿，核心是把「代码即插件」落地成两条能力线：Python 工具链与 CLI 插件体系。

### 风虫智体 · Python 工具链（新增）

| 能力 | 说明 |
|---|---|
| `python_run` | 运行任意 Python 代码（共享 venv、UTF-8、超时控制、stdout/stderr 分离、大输出自动落盘） |
| `python_save_tool` | 把常用脚本保存为具名小工具，版本化管理（同名代码变更 → 新版本，旧版本留档） |
| `python_run_tool` | 运行已保存小工具，支持参数/环境变量/ stdin/后台 |
| `python_list_tool` / `python_read_tool` | 列举、查看已保存工具（元数据 + 源码 + 最近运行结果） |
| `python_delete_tool` | 软删除（移入 `.removed/`，可手工恢复） |
| `python_task` | 后台任务：查询 / 列表 / 等待，长任务不阻塞会话 |
| `python_history` | 检索运行历史索引（时间、脚本、参数、退出码、耗时） |

- 共享 venv：所有运行共用一个解释器，`-X utf8` 保证中文输出
- 缺失依赖自动 `pip install` 并重试（可关）；仅支持 PyPI 白名单字符包名
- 安全沙箱：workspace 内运行、网络策略文件审计/拦截、环境变量不落日志

### 风虫智体 · CLI 插件体系（新增）

- `cli_anything`：插件式 CLI 框架，每类能力一个 CLI，子命令即插件
- **gimp 插件**（Pillow 引擎）：`project_new` / `layer_add` / `filter_add` / `draw_text` / `export` / `layer_list`
  - 今日实战验证：1280×720 推广封面——建项目 → 加图层 → 上噪点滤镜 → 合成叠加层 → PNG 导出，全流程可用
- **drawio 插件**：项目新建/打开/保存、页面增删改名、连线增删样式、导出渲染（保留历史三轮 141 项验证）
- 统一约定：参数容器化、结构化 JSON 返回、失败返回明确退出码

### 修复与调整

- 修复 `gimp project_new` 传 `background` 参数崩溃问题（改为绘图命令补底色）
- 修复 `filter_add` 的图层参数须为索引（数字）而非图层名
- README 由 v1.0 重写至 v1.1，新增 Web 前端、双模型协作、记忆候选等章节
- 新增 `promo/` 推广物料目录（发行公告、头条文案、gimp 封面源文件）

### 已知问题（暂存）

- `cli_anything.gimp draw_text`：中英文输入均触发插件内部异常（待修复）；临时方案：GDI+/PIL 渲染文字叠加层后由 gimp 合成导出
- 头条编辑器直连上传封面（upload 通道）暂不可用；临时方案：正文贴图 / 手动上传

### 仓库

- 双平台同步：GitCode 主仓库 + Gitee 镜像（`master`→`main` 全绿）
