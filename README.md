# MathTeach Community

用于高中教学资料的中文 XeLaTeX 模板演示。同一份题目源码编译出留有作答空间的学生版，以及显示答案、解析和教师提示的教师版。无需特定 AI Agent 或教师个人目录。

> 社区预览版。版式核心与 MathTeach 2.7.0 Stable 一致；不包含完整教学工程或正式发行门禁。

## 快速开始

1. 安装 Python 3.9+、含 XeLaTeX、CTeX、Fandol 字体与常用 LaTeX 宏包的 TeX Live 或 MiKTeX。在当前目录运行 `python -m pip install -r requirements.txt` 安装 PDF 对照依赖。
2. 在本目录运行 `python build_demo.py`。输出为 `build/student.pdf` 与 `build/teacher.pdf`。
3. 题目、题解、易错点统一在 `examples/exercises.tex` 修改。更换题目后同步更新对应独立验算逻辑，不要把答案硬填进验算过程。

## 演示检查的边界

`verify_demo.py` 用多项式逐次相乘和数列逐项求和重算这两道固定示例，再检查 PDF 中题干、答案以及教师专用文案是否出现在正确版本。它不是通用的推导检查器，也不替代图示检查、逐页视觉复核或独立盲审。

运行 `python test_demo.py`，验证当示例答案被故意改错时，源码校验确实拒绝。

## 许可证

本仓库的模板、演示与脚本采用 [MIT 许可证](LICENSE)。第三方依赖未随仓库分发，适用其各自条款。
