#!/usr/bin/env python3
"""
Linux命令速查表生成器
生成Markdown格式的Linux基础命令速查表
"""

import sys
from pathlib import Path

def generate_cheatsheet(output_path=None):
    """生成Linux命令速查表"""
    
    content = """# Linux基础命令速查表

> 打印此文档或保存为PDF，随时查阅

## 📁 文件与目录操作

| 命令 | 说明 | 常用示例 |
|------|------|----------|
| `ls` | 列出目录内容 | `ls -la` (详细列表含隐藏文件) |
| `cd` | 切换目录 | `cd ~` (回家目录), `cd ..` (上级) |
| `pwd` | 显示当前路径 | `pwd` |
| `mkdir` | 创建目录 | `mkdir -p a/b/c` (创建嵌套) |
| `rmdir` | 删除空目录 | `rmdir empty_dir` |
| `rm` | 删除文件/目录 | `rm -rf dir` ⚠️危险 |
| `cp` | 复制 | `cp -r src dst` (递归复制) |
| `mv` | 移动/重命名 | `mv old.txt new.txt` |
| `touch` | 创建空文件 | `touch file.txt` |

## 📄 文件查看与编辑

| 命令 | 说明 | 常用示例 |
|------|------|----------|
| `cat` | 查看整个文件 | `cat file.txt` |
| `less` | 分页查看 | `less file.txt` (q退出) |
| `head` | 查看文件头部 | `head -n 20 file.txt` |
| `tail` | 查看文件尾部 | `tail -f log.txt` (实时追踪) |
| `nano` | 简易编辑器 | `nano file.txt` |
| `vim` | 高级编辑器 | `vim file.txt` |

## 🔍 搜索与过滤

| 命令 | 说明 | 常用示例 |
|------|------|----------|
| `find` | 查找文件 | `find . -name "*.py"` |
| `grep` | 文本搜索 | `grep -r "TODO" .` |
| `|` | 管道符 | `ls -l \| grep ".txt"` |
| `wc` | 统计行数/字数 | `wc -l file.txt` |
| `sort` | 排序 | `sort file.txt` |
| `uniq` | 去重 | `sort file.txt \| uniq` |

## ⚙️ 系统管理

| 命令 | 说明 | 常用示例 |
|------|------|----------|
| `ps` | 查看进程 | `ps aux` |
| `top` | 实时监控 | `top` |
| `df` | 磁盘空间 | `df -h` |
| `du` | 目录大小 | `du -sh dir/` |
| `free` | 内存使用 | `free -h` |
| `uname` | 系统信息 | `uname -a` |
| `whoami` | 当前用户 | `whoami` |
| `history` | 命令历史 | `history \| grep ssh` |

## 🔐 权限管理

| 命令 | 说明 | 常用示例 |
|------|------|----------|
| `chmod` | 修改权限 | `chmod 755 script.sh` |
| `chown` | 修改所有者 | `sudo chown user:group file` |
| `sudo` | 管理员权限 | `sudo apt update` |
| `su` | 切换用户 | `su - username` |
| `passwd` | 修改密码 | `passwd` |

### 权限数字速查
- `7` = rwx (读+写+执行) = 4+2+1
- `6` = rw- (读+写) = 4+2
- `5` = r-x (读+执行) = 4+1
- `4` = r-- (只读) = 4
- `0` = --- (无权限)

## 🌐 网络操作

| 命令 | 说明 | 常用示例 |
|------|------|----------|
| `ping` | 测试连接 | `ping -c 4 google.com` |
| `curl` | 传输数据 | `curl -O https://url/file` |
| `wget` | 下载文件 | `wget https://url/file` |
| `ssh` | 远程登录 | `ssh user@host` |
| `scp` | 远程复制 | `scp file user@host:/path/` |
| `netstat` | 网络统计 | `netstat -tuln` |
| `ifconfig` | 网络接口 | `ifconfig` (或 `ip addr`) |

## 📦 压缩与解压

| 命令 | 说明 | 常用示例 |
|------|------|----------|
| `tar -czvf` | 压缩为tar.gz | `tar -czvf archive.tar.gz dir/` |
| `tar -xzvf` | 解压tar.gz | `tar -xzvf archive.tar.gz` |
| `zip` | 压缩为zip | `zip -r archive.zip dir/` |
| `unzip` | 解压zip | `unzip archive.zip` |

### tar参数记忆法
- **c**reate (创建)
- e**x**tract (解压)
- **z**ip (gzip压缩)
- **v**erbose (显示详情)
- **f**ile (指定文件名)

## ⌨️ 快捷键

| 快捷键 | 功能 |
|--------|------|
| `Tab` | 自动补全 |
| `Ctrl + C` | 终止命令 |
| `Ctrl + Z` | 暂停命令 |
| `Ctrl + D` | 退出终端 |
| `Ctrl + L` | 清屏 |
| `Ctrl + A` | 光标到行首 |
| `Ctrl + E` | 光标到行尾 |
| `Ctrl + R` | 搜索历史命令 |
| `Ctrl + W` | 删除前一个单词 |
| `Alt + D` | 删除后一个单词 |

## 🔄 命令历史

| 语法 | 说明 |
|------|------|
| `!!` | 上一条命令 |
| `!n` | 第n条历史命令 |
| `!string` | 最近以string开头的命令 |
| `history` | 查看历史记录 |
| `Ctrl + R` | 反向搜索历史 |

## 📝 重定向

| 符号 | 说明 | 示例 |
|------|------|------|
| `>` | 输出到文件(覆盖) | `ls > files.txt` |
| `>>` | 输出到文件(追加) | `echo "new" >> file.txt` |
| `2>` | 错误输出到文件 | `command 2> error.log` |
| `<` | 从文件读取输入 | `sort < file.txt` |
| `\|` | 管道(传递输出) | `cat file.txt \| grep "test"` |

## 💡 实用技巧

### 1. 组合命令
```bash
# 查找并删除
find . -name "*.tmp" -delete

# 查找并压缩
tar -czvf backup.tar.gz $(find . -name "*.txt")

# 批量重命名
for f in *.jpg; do mv "$f" "${f%.jpg}.png"; done
```

### 2. 安全实践
- ⚠️ **永远不要**运行 `rm -rf /` 或 `rm -rf *`
- 使用 `rm` 前先用 `ls` 确认
- 重要操作前先备份
- 使用 `sudo` 时三思而后行

### 3. 快速定位
```bash
# 查找命令位置
which python    # => /usr/bin/python

# 查找文件位置
locate filename   # 需要先运行 updatedb

# 查看命令帮助
command --help    # 大多数命令支持
man command       # 查看手册页
```

## 🎯 学习建议

1. **每天学5个命令**，坚持30天
2. **多实践**，在虚拟机或测试环境尝试
3. **使用Tab补全**，减少输入错误
4. **查看帮助**，遇到命令不知道用 `--help` 或 `man`
5. **记笔记**，把常用命令记录下来

---

**记住：** Linux不是靠死记硬背，而是靠**多实践**！

有问题？运行 `man command` 或 `command --help` 查看官方帮助。
"""

    # 输出到文件或标准输出
    if output_path:
        output_file = Path(output_path)
        output_file.write_text(content, encoding='utf-8')
        print(f"✅ 速查表已生成: {output_file.absolute()}")
        return str(output_file.absolute())
    else:
        print(content)
        return None

def main():
    """主函数"""
    if len(sys.argv) > 1:
        output_path = sys.argv[1]
        generate_cheatsheet(output_path)
    else:
        # 默认输出到当前目录
        default_path = Path(__file__).parent.parent / "assets" / "linux_cheatsheet.md"
        generate_cheatsheet(str(default_path))

if __name__ == "__main__":
    main()
