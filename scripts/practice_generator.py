#!/usr/bin/env python3
"""
Linux实践练习题生成器
生成不同难度级别的Linux命令练习题
"""

import random
import sys
from pathlib import Path

# 练习题数据库
QUESTIONS = {
    "基础级": [
        {
            "question": "如何查看当前所在的目录路径？",
            "answer": "pwd",
            "hint": "Print Working Directory",
            "explanation": "`pwd`命令显示当前工作目录的完整路径"
        },
        {
            "question": "列出当前目录下的所有文件（包括隐藏文件）？",
            "answer": "ls -a",
            "hint": "all",
            "explanation": "`ls -a` 显示所有文件，包括以.开头的隐藏文件"
        },
        {
            "question": "如何回到家目录？",
            "answer": "cd ~",
            "hint": "tilde符号",
            "explanation": "`cd ~` 或简单的 `cd` 都能回到家目录"
        },
        {
            "question": "创建一个名为'test'的目录",
            "answer": "mkdir test",
            "hint": "make directory",
            "explanation": "`mkdir` 用于创建新目录"
        },
        {
            "question": "查看文件file.txt的内容",
            "answer": "cat file.txt",
            "hint": "concatenate",
            "explanation": "`cat` 命令用于查看文件内容、连接文件"
        }
    ],
    
    "进阶级": [
        {
            "question": "递归删除一个名为'old_dir'的目录及其所有内容",
            "answer": "rm -r old_dir",
            "hint": "recursive",
            "explanation": "`rm -r` 递归删除目录及其内容，⚠️ 小心使用！"
        },
        {
            "question": "在file.txt中搜索包含'error'的行",
            "answer": "grep 'error' file.txt",
            "hint": "global regular expression print",
            "explanation": "`grep` 用于在文件中搜索指定的文本模式"
        },
        {
            "question": "将file.txt的权限设置为所有者可读可写，其他人只读",
            "answer": "chmod 644 file.txt",
            "hint": "6=rw, 4=r",
            "explanation": "644 = rw-r--r-- ，数字权限：4=读，2=写，1=执行"
        },
        {
            "question": "查找当前目录及子目录中所有.py文件",
            "answer": "find . -name '*.py'",
            "hint": "不要忘记引号",
            "explanation": "`find` 命令用于在指定路径下查找文件"
        },
        {
            "question": "查看系统的磁盘使用情况（人类可读格式）",
            "answer": "df -h",
            "hint": "disk free, human-readable",
            "explanation": "`df -h` 显示磁盘空间使用情况，'-h'让大小更易读"
        }
    ],
    
    "高级级": [
        {
            "question": "统计当前目录下所有.py文件的行数",
            "answer": "find . -name '*.py' -exec wc -l {} +",
            "hint": "组合find和wc",
            "explanation": "使用`-exec`参数对find找到的每个文件执行命令"
        },
        {
            "question": "实时查看/var/log/syslog的变化",
            "answer": "tail -f /var/log/syslog",
            "hint": "follow",
            "explanation": "`tail -f` 会持续显示文件新增的内容，常用于监控日志"
        },
        {
            "question": "将命令的输出同时保存到文件和显示在屏幕",
            "answer": "command | tee output.txt",
            "hint": "T型管道",
            "explanation": "`tee` 命令从标准输入读取，同时输出到文件和标准输出"
        },
        {
            "question": "查找/var目录下大于100MB的文件",
            "answer": "find /var -size +100M",
            "hint": "size参数",
            "explanation": "`find` 的 `-size` 参数可以按文件大小查找"
        },
        {
            "question": "压缩当前目录为backup.tar.gz",
            "answer": "tar -czvf backup.tar.gz .",
            "hint": "create, gzip, verbose, file",
            "explanation": "`tar -czvf` 创建gzip压缩的tar包"
        }
    ]
}

def generate_practice(level=None, num_questions=5):
    """生成练习题"""
    
    if level:
        levels = [level]
    else:
        levels = list(QUESTIONS.keys())
    
    selected_questions = []
    
    for lvl in levels:
        questions = QUESTIONS.get(lvl, [])
        if questions:
            sampled = random.sample(questions, min(num_questions, len(questions)))
            for q in sampled:
                q['level'] = lvl
                selected_questions.append(q)
    
    return selected_questions

def print_question(q, show_hint=False, show_answer=False):
    """打印题目"""
    print(f"\n{'='*60}")
    print(f"【{q['level']}】")
    print(f"题目: {q['question']}")
    
    if show_hint:
        print(f"💡 提示: {q['hint']}")
    
    if show_answer:
        print(f"✅ 答案: {q['answer']}")
        print(f"📝 解释: {q['explanation']}")
    
    print(f"{'='*60}\n")

def interactive_mode():
    """交互式练习模式"""
    print("🐧 Linux命令练习题库")
    print("="*60)
    print("选择难度级别:")
    print("  1. 基础级 - 适合初学者")
    print("  2. 进阶级 - 需要一些经验")
    print("  3. 高级级 - 挑战自己")
    print("  4. 全部混合")
    print("  5. 退出")
    print("="*60)
    
    while True:
        choice = input("\n请选择 (1-5): ").strip()
        
        if choice == '5':
            print("👋 再见！继续练习Linux命令吧！")
            break
        
        if choice == '4':
            level = None
            level_name = "全部混合"
        elif choice == '1':
            level = "基础级"
            level_name = level
        elif choice == '2':
            level = "进阶级"
            level_name = level
        elif choice == '3':
            level = "高级级"
            level_name = level
        else:
            print("❌ 无效选择，请重新输入")
            continue
        
        questions = generate_practice(level, num_questions=3)
        
        print(f"\n🎯 {level_name} - 练习题")
        print("="*60)
        
        for i, q in enumerate(questions, 1):
            print(f"\n题目 {i}/{len(questions)}")
            print_question(q)
            
            user_answer = input("你的答案 (输入'skip'跳过, 'hint'获取提示): ").strip()
            
            if user_answer.lower() == 'skip':
                print(f"✅ 答案是: {q['answer']}")
                print(f"📝 解释: {q['explanation']}")
                continue
            
            if user_answer.lower() == 'hint':
                print(f"💡 提示: {q['hint']}")
                user_answer = input("现在试试回答: ").strip()
            
            # 简单答案匹配（忽略大小写和多余空格）
            if user_answer.lower().strip() == q['answer'].lower().strip():
                print("🎉 正确！")
            else:
                print(f"❌ 不正确")
                print(f"✅ 正确答案: {q['answer']}")
            
            print(f"📝 解释: {q['explanation']}")
        
        cont = input("\n继续练习？(y/n): ").strip().lower()
        if cont != 'y':
            print("👋 再见！继续练习Linux命令吧！")
            break

def generate_quiz_file(output_path, level=None, num_questions=10):
    """生成练习题文件"""
    
    questions = generate_practice(level, num_questions)
    
    content = f"""# Linux命令练习题

生成时间: {Path(__file__).stem}
难度级别: {level if level else '全部'}

---

"""
    
    for i, q in enumerate(questions, 1):
        content += f"""
## 题目 {i} ({q['level']})

**问题:** {q['question']}

**提示:** || {q['hint']} ||

**答案:** || {q['answer']} ||

**解释:** || {q['explanation']} ||

---
"""
    
    output_file = Path(output_path)
    output_file.write_text(content, encoding='utf-8')
    print(f"✅ 练习题已生成: {output_file.absolute()}")
    
    return str(output_file.absolute())

def main():
    """主函数"""
    
    if len(sys.argv) == 1:
        # 无参数，进入交互模式
        interactive_mode()
    elif len(sys.argv) >= 2:
        output_path = sys.argv[1]
        
        level = None
        if len(sys.argv) >= 3:
            level_arg = sys.argv[2]
            if level_arg in QUESTIONS:
                level = level_arg
        
        num_questions = 10
        if len(sys.argv) >= 4:
            try:
                num_questions = int(sys.argv[3])
            except ValueError:
                pass
        
        generate_quiz_file(output_path, level, num_questions)

if __name__ == "__main__":
    main()
