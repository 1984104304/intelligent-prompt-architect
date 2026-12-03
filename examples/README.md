# Illustrative examples (not benchmark outputs)

These are authored demonstrations, not recordings of model executions.

## Quick

Input: “优化：背景换纯白，物体别变。”

Instruction: 将当前图片的背景替换为纯白色，保持主体的结构、比例、颜色和细节不变，不修改其他内容。

## Context

Input: “只改标题，别动别的。” Context: approved editable design v2 is supplied.

Instruction: 仅修改已批准的 v2 可编辑设计中的标题排版。保留原始文案、其他文字、素材、主体构图和视觉规范；直接更新实际文字图层，重新渲染完整画面，核对非标题区域保持不变。本次不重做其他内容。

## Engineering

Input: “写条指令让代理修好登录问题。” Context: repository available; test commands unknown.

Instruction: Inspect the repository's applicable instructions and authentication flow, reproduce the reported login failure where possible, and implement a targeted fix that preserves unrelated behavior. Use the actual test commands defined in the repository and add a relevant regression test when feasible. Report changed files, actual test results, and unresolved blockers; do not claim a passing test that was not run.

## Diagnosis

Input: “上次图里主体变形了，给我修正指令。” Context: output exists, references are not verified.

Instruction: 对照实际成品与已确认主体参考，检查引用绑定、主体比例、关键结构、编辑范围和生成工具限制，区分观察到的偏差与尚未验证的原因。仅对失真的主体执行定向修正，保留已确认的其他区域；若无法取得权威参考，先报告阻断，不自行补造结构。完成后对照参考检查关键几何特征及修改范围。
