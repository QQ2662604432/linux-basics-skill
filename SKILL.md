---
name: linux-basics
description: Linux基础指令教学工具 - 为Linux初学者提供常用命令的互动式教学。当用户询问Linux命令、需要学习Linux基础操作、或者想了解某个具体命令的用法时使用此技能。支持中英文命令对照、实战示例和常见错误提示。**现代学习方式：不需要死记硬背，只要知道有这个命令，具体用法问AI！**
---

# Linux基础指令教学

## 💡 现代学习理念（必读！）

> **重要:** 你**不需要**死记硬背所有Linux命令！
> 
> **新的学习方式:**
> 1. **知道有这个命令** → 能做什么事（浏览一遍速查表）
> 2. **大概知道怎么用** → 基本语法（看一遍例子）
> 3. **不会就问AI** → "chmod怎么用？" / "查找文件的命令是什么？"
> 
> **举例:**
> - ❌ 不需要记住: `chmod 755` 代表什么
> - ✅ 只需要记住: **"好像有个chmod命令可以改权限"**
> - ✅ 然后问AI: `"chmod怎么用？755是什么意思？"`
> 
> **AI时代的学习法宝:**
> - 🧠 大脑用来**理解概念**，不是当硬盘
> - 🤖 AI用来**查具体语法**，随时问
> - 💪 多实践，用多了自然就记住了
> 
> **详细教程:** 查看 `references/ai-assisted-learning.md` 获取完整的"AI辅助学习"教程！

## 🎮 趣味教学：《我的世界》玩家专场

> **特别篇:** 用《我的世界》理解Linux，超形象！
> 
> 已经有玩家贡献了这个创意教学！完整版查看 `references/minecraft-analogy.md`

### 快速类比

| 《我的世界》 | Linux | 说明 |
|-------------|-------|------|
| 命令方块 | 终端 (Terminal) | 输入指令的地方 |
| 坐标 (X Y Z) | 路径 (/home/user) | 在哪里 |
| 方块 | 文件/目录 | 系统中的东西 |
| 创造模式 | root用户 (#) | 可以为所欲为 |
| 生存模式 | 普通用户 ($) | 有限权限 |

### 基础操作类比

**查看当前位置:**
```
《我的世界》: F3查看坐标: X: 123 Y: 64 Z: 456
Linux: pwd                       # 输出: /home/username
```

**查看周围有什么:**
```
《我的世界》: 看周围有什么方块
Linux: ls                        # 列出当前目录的文件
```

**进入某个地方:**
```
《我的世界》: 走到某个地方 或 /tp 传送到坐标
Linux: cd Documents/            # 进入Documents目录
```

**放置方块（创建文件）:**
```
《我的世界》: 拿着方块右键放置
Linux: touch file.txt            # 创建空文件
```

### 💡 《我的世界》玩家的优势

你已经懂的概念：
- ✅ **命令概念** - 你早就用过 `/tp`, `/give`, `/gamemode` 了！
- ✅ **路径概念** - 坐标 (X Y Z) = 路径 (`/home/user`)
- ✅ **权限概念** - 创造模式 = root, 生存模式 = 普通用户
- ✅ **探索精神** - 你早就习惯在方块世界里探索了！

**你只需要学：**
1. Linux命令名称（但不需要记住，知道有这个东西就够了）
2. 具体语法（忘了就问AI，就像查《我的世界》wiki）
3. 多实践（就像你学《我的世界》一样）

### 🎯 实战：《我的世界》玩家的第一天Linux

```bash
# 1. 你默认在Home目录（就像重生点）
pwd                              # 查看当前位置

# 2. 看看周围有什么（就像看周围方块）
ls                               # 列出文件

# 3. 进入某个地方（就像走到某个生物群系）
cd Documents/                    # 进入Documents目录
pwd                              # 确认位置

# 4. 创建一个文件（就像放置方块）
touch readme.txt                # 创建一个空文件
ls                               # 查看是否创建成功
```

**详细教程:** 查看 `references/minecraft-analogy.md` 获取完整教学！

---

## 概述

这个技能为Linux初学者提供系统化、互动式的基础指令教学。**采用现代AI辅助学习方式，不需要死记硬背！**

通过清晰的分类、实用的示例和常见错误提示，帮助用户快速掌握Linux命令行操作。

**核心理念:** 知道有这个命令就够了，具体用法随时问AI！

## 使用场景

- 用户询问"Linux常用命令有哪些"
- 用户想学习特定命令（如`ls`、`cd`、`grep`等）的用法
- 用户遇到Linux命令错误需要解释
- 用户需要从Windows/Mac过渡到Linux
- 用户需要快速查阅命令语法

## 核心教学内容

### 1. 文件与目录操作

#### `ls` - 列出目录内容
```bash
ls              # 列出当前目录文件
ls -l           # 详细列表格式
ls -a           # 显示隐藏文件
ls -lh          # 人类可读的文件大小
```

**常见错误：**
- ❌ `ls -l /nonexistent` → 目录不存在
- ✅ 使用 `ls -l ~` 查看家目录

#### `cd` - 切换目录
```bash
cd /home        # 切换到绝对路径
cd ~            # 回到家目录
cd ..           # 返回上级目录
cd -            # 返回上一个目录
cd              # 回到家目录（等同于cd ~）
```

**小白提示：** Linux路径区分大小写！`/Home` 和 `/home` 是不同的。

#### `pwd` - 显示当前目录
```bash
pwd             # 显示当前工作目录的完整路径
```

#### `mkdir` - 创建目录
```bash
mkdir mydir          # 创建单个目录
mkdir -p a/b/c       # 创建嵌套目录
mkdir dir1 dir2      # 同时创建多个目录
```

#### `rmdir` / `rm` - 删除目录/文件
```bash
rmdir emptydir      # 删除空目录
rm file.txt         # 删除文件
rm -r mydir         # 递归删除目录（小心使用！）
rm -rf mydir        # 强制删除（极度危险！）
```

**⚠️ 危险警告：** `rm -rf /` 会删除整个系统！永远不要运行。

#### `cp` - 复制文件/目录
```bash
cp file1.txt file2.txt     # 复制文件
cp -r dir1 dir2            # 递归复制目录
cp file.txt /backup/       # 复制到指定目录
```

#### `mv` - 移动/重命名文件
```bash
mv old.txt new.txt    # 重命名文件
mv file.txt /tmp/     # 移动文件到目录
mv dir1 dir2          # 移动目录
```

### 2. 文件查看与编辑

#### `cat` - 查看文件内容
```bash
cat file.txt               # 显示整个文件
cat file1.txt file2.txt    # 连接多个文件并显示
```

#### `less` / `more` - 分页查看文件
```bash
less longfile.txt    # 分页查看（可上下滚动）
more longfile.txt    # 分页查看（只能向下）
```

**操作提示：** 在`less`中按`q`退出，`空格`下一页，`b`上一页。

#### `head` / `tail` - 查看文件头部/尾部
```bash
head file.txt        # 查看前10行
head -n 20 file.txt # 查看前20行
tail file.txt        # 查看后10行
tail -f log.txt     # 实时追踪文件变化（查看日志很有用）
```

#### `nano` / `vim` - 文本编辑器
```bash
nano file.txt       # 简易编辑器（新手友好）
vim file.txt        # 强大编辑器（学习曲线陡峭）
```

**nano基础操作：**
- `Ctrl + O` 保存
- `Ctrl + X` 退出
- `Ctrl + K` 剪切行
- `Ctrl + U` 粘贴

### 3. 文件搜索与过滤

#### `find` - 搜索文件
```bash
find . -name "*.txt"           # 当前目录查找所有txt文件
find /home -type f -name "*.log"  # 查找普通文件
find . -type d -name "test"    # 查找目录
```

#### `grep` - 文本搜索
```bash
grep "error" log.txt           # 在文件中搜索"error"
grep -r "TODO" .              # 递归搜索目录
grep -i "error" log.txt       # 忽略大小写
grep -n "error" log.txt       # 显示行号
```

#### `|` (管道符) - 命令组合
```bash
ls -l | grep ".txt"          # 列出文件并过滤出txt文件
cat file.txt | head -n 5     # 查看文件前5行
ps aux | grep python          # 查找python进程
```

**核心概念：** 管道符将前一个命令的输出作为后一个命令的输入。

### 4. 系统信息与管理

#### `ps` - 查看进程
```bash
ps aux          # 查看所有进程
ps -ef          # 完整格式查看进程
```

#### `top` / `htop` - 实时监控系统
```bash
top             # 实时查看进程（按q退出）
htop            # 更友好的实时监控（如果安装）
```

#### `df` - 磁盘空间
```bash
df -h           # 人类可读的磁盘使用情况
```

#### `du` - 目录空间使用
```bash
du -sh /home    # 查看目录总大小
du -h --max-depth=1    # 查看当前目录下各子目录大小
```

#### `free` - 内存使用
```bash
free -h         # 人类可读的内存使用情况
```

#### `uname` - 系统信息
```bash
uname -a        # 显示所有系统信息
```

### 5. 权限管理

#### `chmod` - 修改权限
```bash
chmod 755 script.sh    # rwxr-xr-x (所有者全权限，其他人读执行)
chmod 644 file.txt     # rw-r--r-- (所有者读写，其他人只读)
chmod +x script.sh     # 添加执行权限
```

**权限数字含义：**
- 4 = read (r)
- 2 = write (w)
- 1 = execute (x)
- 示例：7 = 4+2+1 = rwx

#### `chown` - 修改所有者
```bash
sudo chown user:group file.txt    # 修改所有者和组
sudo chown -R user:group dir/    # 递归修改
```

#### `sudo` - 超级用户权限
```bash
sudo apt update        # 以管理员权限运行命令
sudo !!               # 用sudo重新运行上一条命令
```

**⚠️ 警告：** 小心使用sudo，错误的命令可能损坏系统。

### 6. 网络操作

#### `ping` - 测试网络连接
```bash
ping google.com       # 测试连接到Google
ping -c 4 8.8.8.8   # 只ping 4次
```

#### `curl` / `wget` - 下载文件
```bash
curl -O https://example.com/file.zip    # 下载文件
wget https://example.com/file.zip       # 下载文件
```

#### `ssh` - 远程登录
```bash
ssh user@192.168.1.100    # SSH连接到远程服务器
ssh -p 2222 user@host      # 指定端口连接
```

#### `scp` - 远程复制文件
```bash
scp file.txt user@remote:/path/    # 上传文件
scp user@remote:/path/file .       # 下载文件
```

### 7. 压缩与解压

#### `tar` - 打包与压缩
```bash
tar -czvf archive.tar.gz dir/    # 压缩目录
tar -xzvf archive.tar.gz         # 解压到当前目录
tar -xzvf archive.tar.gz -C /target/  # 解压到指定目录
```

**参数解释：**
- `c` = create (创建)
- `x` = extract (解压)
- `z` = gzip压缩
- `v` = verbose (显示详情)
- `f` = file (指定文件名)

#### `zip` / `unzip`
```bash
zip -r archive.zip dir/         # 压缩为zip
unzip archive.zip               # 解压zip
```

### 8. 实用技巧

#### 命令历史
```bash
history              # 查看命令历史
!!                  # 重复上一条命令
!n                  # 运行历史中第n条命令
!string             # 运行最近以string开头的命令
Ctrl + R            # 搜索历史命令（反向搜索）
```

#### 自动补全
- `Tab` 键：自动补全命令或文件名
- 按两次`Tab`：显示所有可能的补全

#### 快捷键
- `Ctrl + C`：终止当前命令
- `Ctrl + Z`：暂停当前命令（可用`fg`恢复）
- `Ctrl + D`：退出当前终端
- `Ctrl + L`：清屏（等同于`clear`）
- `Ctrl + A`：光标移到行首
- `Ctrl + E`：光标移到行尾

#### 重定向
```bash
command > file.txt     # 输出到文件（覆盖）
command >> file.txt    # 输出到文件（追加）
command 2> error.log   # 错误输出到文件
command < input.txt    # 从文件读取输入
```

## 学习路径建议

### 第1周：基础生存命令
1. `pwd`, `ls`, `cd` - 导航文件系统
2. `mkdir`, `rmdir`, `touch` - 创建文件和目录
3. `cp`, `mv`, `rm` - 管理文件和目录

### 第2周：文件操作
1. `cat`, `less`, `head`, `tail` - 查看文件
2. `nano` - 编辑文件
3. `find`, `grep` - 搜索文件和內容

### 第3周：系统管理
1. `ps`, `top`, `df`, `du`, `free` - 监控系统
2. `chmod`, `chown`, `sudo` - 权限管理

### 第4周：网络与高级
1. `ping`, `curl`, `ssh` - 网络操作
2. `tar`, `zip` - 压缩解压
3. 管道符、重定向、shell脚本基础

## 常见错误与解决方案

| 错误提示 | 原因 | 解决方案 |
|---------|------|---------|
| `command not found` | 命令不存在或路径错误 | 检查拼写，确认已安装 |
| `Permission denied` | 权限不足 | 使用`sudo`或修改权限 |
| `No such file or directory` | 文件/目录不存在 | 检查路径，使用`ls`确认 |
| `Is a directory` | 对目录执行了文件操作 | 使用`-r`参数或指定文件 |
| `Not a directory` | 对文件执行了目录操作 | 检查路径类型 |

## 教学资源

### 在线练习
- [Linux Journey](https://linuxjourney.com/) - 互动式Linux教程
- [OverTheWire Bandit](https://overthewire.org/wargames/bandit/) - 通过游戏学习Linux

### 速查表
本技能提供命令速查表，用户可随时请求查看：
- 文件操作速查表
- 权限管理速查表
- 网络命令速查表
- 快捷键速查表

## 互动功能

当用户使用此技能时，可以：
1. **请求具体命令讲解** - "详细解释`grep`命令"
2. **查看示例** - "给我看`find`命令的例子"
3. **测试理解** - "出一个关于`chmod`的练习题"
4. **疑难解答** - "为什么我的`rm`命令删不掉文件？"
5. **获取速查表** - "给我一个常用命令的PDF"

## 资源文件

### scripts/
包含实用脚本：
- `generate_cheatsheet.sh` - 生成命令速查表
- `practice_generator.py` - 生成练习题

### references/
详细参考文档：
- `command_reference.md` - 完整命令参考
- `common_errors.md` - 常见错误汇总
- `learning_roadmap.md` - 学习路线图

### assets/
教学资源：
- `cheatsheet_template.md` - 速查表模板
- `exercise_sets/` - 练习题集

---

**提示：** 学习Linux最好的方式是**多实践**！不要害怕犯错，勇于尝试（在测试环境中）。
