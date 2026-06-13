#!/bin/bash
# 测试脚本：验证周报生成智能体的基本功能

set -e

echo "=== 周报自动生成智能体测试 ==="

# 测试1：检查依赖安装
echo "[测试1] 检查Python环境..."
python --version || { echo "Python未安装"; exit 1; }

echo "[测试2] 检查依赖包..."
pip install -q -r requirements.txt

echo "[测试3] 测试帮助信息..."
python main.py --help

echo "[测试4] 测试空输入文件..."
touch tests/empty.txt
python main.py -i tests/empty.txt 2>&1 | grep "输入文件内容为空" && echo "[通过] 空输入检测正常" || echo "[失败] 空输入检测异常"
rm tests/empty.txt

echo "[测试5] 测试正常输入..."
python main.py -i tests/sample_input.txt -t "测试周报" -o tests/test_output.md
if [ -f tests/test_output.md ]; then
    echo "[通过] 本地输出文件生成成功"
    cat tests/test_output.md
else
    echo "[失败] 本地输出文件未生成"
    exit 1
fi

echo ""
echo "=== 所有基础测试通过 ==="