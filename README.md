# win-vind 默认键位映射汇总工具

中文 | [English](README.en.md)

## 项目简介

这个 Python 脚本用来汇总 [win-vind](https://github.com/pit-ray/win-vind) 的所有默认键位映射。win-vind 是一个为 Windows 设计的 Vim 风格输入设备驱动程序。

官方文档里的默认映射是按 win-vind 的五个版本（tiny、small、normal、big、huge）从小到大递增记录的——想要一份 huge 版本的全量键位表，得在五份文档之间来回切。这个脚本把五个版本的映射全部抓下来、按标题合并，拼成一份等价于 huge 版本的完整键位表，方便查阅和学习。

## 功能特点

1. 从 win-vind 官方文档中提取所有版本的默认键位映射。
2. 合并相同标题（h2 和 h3）下的表格数据。
3. 为每个表格添加 `source_type` 列，标识数据来源（tiny、small、normal、big、huge）。
4. 将合并后的数据按 h2 标题分组，生成独立的 Markdown 文件。
5. 实现了错误处理和重试机制，提高数据获取的可靠性。
6. 进行数据完整性检查，确保没有遗漏任何行。

## 使用方法

1. 安装依赖：

```bash
pip install -r requirements.txt
```

2. 运行脚本：

```bash
python get_keymap.py
```

3. 脚本会在当前目录下创建 `output_md_files` 文件夹，里面是按 h2 标题分组的 Markdown 文件。

## 注意事项

- 脚本会在每个 URL 请求之间等待 20 秒，避免对服务器造成过大压力。
- 遇到网络错误会自动重试，最多 3 次，每次间隔 10 秒。
- 生成的 Markdown 中特殊字符（如 `<`、`>`、`|`）已做转义处理，确保表格正确渲染。

## 输出结果

- 脚本生成多个 Markdown 文件，每个对应一个主要的 h2 标题。
- 每个文件包含相关的 h3 小节和对应的键位映射表格。
- 表格中多一列 `source_type`，标明这一行来自哪个 win-vind 版本。

已生成的键位表（`output_md_files/` 目录）：

- [Command Mode](output_md_files/Command_Mode.md)
- [Edit Mode](output_md_files/Edit_Mode.md)
- [GUI Normal Mode](output_md_files/GUI_Normal_Mode.md)
- [Insert Mode](output_md_files/Insert_Mode.md)
- [Resident Mode](output_md_files/Resident_Mode.md)
- [Visual Mode](output_md_files/Visual_Mode.md)

## 说明

脚本只做抓取与合并，不包含 win-vind 本身的任何代码。键位含义、版本差异以 [win-vind 官方文档](https://pit-ray.github.io/win-vind/) 为准。
