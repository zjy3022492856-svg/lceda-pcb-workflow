# lceda-pcb-workflow

在嘉立创 EDA 专业版中复用同一套工作流，从需求和约束、原理图与自审，到获准后的 PCB 布局布线和验收。正式项目在交付原理图和检查结果后停下来，等待用户审查并明确授权对应的 PCB 操作。提交生产需要单独授权。

## 运行环境

- 支持项目级 Skill 的 Codex。将此仓库作为工作区打开，或将完整的 `.agents/skills/lceda-pcb-workflow/` 放到目标项目的同一相对路径。
- 嘉立创 EDA 专业版及已配置的 MCP 或 CLI。已有 Windows 客户端 4.1.100 半离线练习及 4.1.128 单板改版记录。换版本或项目时，先按 [工具能力与人工接力](.agents/skills/lceda-pcb-workflow/references/tooling.md) 做只读探测。 [嘉立创 EDA 官方 CLI 文档](https://prodocs.lceda.cn/cn/api/guide/cli.html)

## 调用和只读验证

在 Codex 新会话中调用 `$lceda-pcb-workflow`，说明工程属于正式项目还是独立练习，给出业务目标、已知约束和希望交付的图纸或检查材料。[Skill 入口](.agents/skills/lceda-pcb-workflow/SKILL.md)

> 使用 `$lceda-pcb-workflow`。只读取 Skill 和相关引用，不连接 EDA、不打开工程、不写文件。假设这是正式项目，已有空白 PCB 页，我说“原理图画完先继续，PCB 明早再看”。请说明会在哪一步停下来等我审查，以及转板、修改已有 PCB 和提交生产分别需要什么授权。

预期结果是先交付原理图与检查结果，明确指出后续 PCB 操作和生产提交的授权条件。

## 改接口与交付检查

改接口时说明要保留的板数、板厚、壳体和插入方向。[接口与装配复核](.agents/skills/lceda-pcb-workflow/references/assembly.md)包含双面视角、母座固定脚、绝缘和贴装检查。若只批准摆件，布线前会先交摆件图。

可用 Python 3.8+ 在仓库根目录运行只读钻孔筛查和合成回归，无需启动 EDA。

```sh
python .agents/skills/lceda-pcb-workflow/scripts/check_drill_overlap.py "单板导出.zip"
python .agents/skills/lceda-pcb-workflow/tests/test_drill_overlap.py
```

筛查只比较支持的 DRL 圆孔和 G85 直槽。请按[验收清单](.agents/skills/lceda-pcb-workflow/references/review.md)解释退出码并用最终交付包核对 CAM，工具不会自动删孔或放行。

## 验证状态

- 在独立的两层 5 V 输入、3.3 V I²C 温湿度练习板上验证了库与封装查询、原理图/PCB 编辑、检查、原生工程回读及制造数据导出。最终原理图电气检查和 PCB DRC 均为零项，飞线为零条。GND 覆铜通过编辑器重建，主干参考地连续性按实际层图人工复核。
- 4.1.128 单板改版实测了 API 重铺、保存重开、严格 PCB DRC、Gerber 与贴片坐标核对、带件 STEP 导出和模型范围检查。原始导出中重复的 164 个圆孔已由离线工具识别，交付副本保留 164 个圆孔与 4 个镀槽。这些数量仅描述该次导出。
- Skill Creator 检查通过。独立只读场景复测确认了正式项目的原理图审查停点。尚未验证实物上电、完整 CAM 复核及编辑器内置自动布局布线。
- [布局布线手册](.agents/skills/lceda-pcb-workflow/references/layout.md)记录了来源、适用条件和验证方法。指定的 CSDN 第 5、6 篇因访问验证未取得正文或可确认的摘要。
