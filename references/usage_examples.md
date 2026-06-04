# Linux基础指令教学 Skill - 使用示例

本文档展示如何使用linux-basics skill帮助用户学习Linux命令。

## 🎯 Skill功能概述

这个skill提供：
1. **系统化教学** - 从基础到高级的Linux命令教学
2. **互动练习** - 生成练习题测试理解
3. **速查表生成** - 快速生成命令参考文档
4. **错误解答** - 解释常见错误和解决方案
5. **学习路线** - 提供结构化的学习路径

---

## 📚 使用场景示例

### 场景1: 用户询问基础命令

**用户问题:**
> "Linux中如何查看当前目录有哪些文件？"

**Skill响应:**
```bash
# 使用 ls 命令列出目录内容

ls              # 基本列出文件
ls -l           # 详细列表格式
ls -a           # 显示隐藏文件
ls -lh          # 人类可读的文件大小

# 常用组合
ls -la          # 详细列表 + 隐藏文件
ls -lt          # 按时间排序
```

**额外提示:**
- `ls` 是最常用的Linux命令之一
- 隐藏文件以 `.` 开头（如 `.bashrc`）
- 使用 `Tab` 键可以自动补全文件名

---

### 场景2: 用户想学习特定命令

**用户问题:**
> "详细解释 chmod 命令怎么用"

**Skill响应:**

#### `chmod` - 修改文件权限

**功能:** 改变文件或目录的访问权限

**权限数字计算:**
- `4` = read (r) - 读权限
- `2` = write (w) - 写权限  
- `1` = execute (x) - 执行权限

**常用权限组合:**
```bash
chmod 755 file.sh    # rwxr-xr-x (所有者全权限，其他人读+执行)
chmod 644 file.txt   # rw-r--r-- (所有者读写，其他人只读)
chmod 700 private/   # rwx------ (只有所有者有全权限)
```

**符号模式:**
```bash
chmod u+x file.sh    # 给所有者添加执行权限
chmod go-w file.txt  # 移除组和其他人的写权限
chmod a+r file.txt   # 给所有人添加读权限
```

**提示:**
- `u` = user (所有者)
- `g` = group (组)
- `o` = others (其他人)
- `a` = all (所有人)
- `+` = 添加权限
- `-` = 移除权限

---

### 场景3: 用户遇到错误

**用户问题:**
> "我运行 `rm file.txt` 时报错 'Permission denied'，怎么办？"

**Skill响应:**

#### 错误: Permission denied

**原因:** 当前用户没有操作该文件的权限

**解决方案:**

**方案1: 使用 sudo (需要管理员权限)**
```bash
sudo rm file.txt
```

**方案2: 修改文件权限**
```bash
# 查看文件权限
ls -l file.txt

# 修改权限（如果我是所有者）
chmod 644 file.txt

# 现在可以删除了
rm file.txt
```

**方案3: 修改文件所有者**
```bash
sudo chown $USER:$USER file.txt
rm file.txt
```

**预防措施:**
- 使用 `ls -l` 查看文件权限后再操作
- 不要随意使用 `sudo`，确认命令安全后再执行
- 了解权限数字含义：7=4+2+1=rwx

---

### 场景4: 生成练习题

**用户问题:**
> "给我出几道Linux基础命令的练习题"

**Skill响应:**

#### 🐧 Linux命令练习题（基础级）

**题目1:**
如何查看当前所在的目录路径？

<details>
<summary>💡 点击查看提示</summary>
Print Working Directory
</details>

<details>
<summary>✅ 点击查看答案</summary>
答案: `pwd`

解释: `pwd` 命令显示当前工作目录的完整路径
</details>

---

**题目2:**
列出当前目录下的所有文件（包括隐藏文件）？

<details>
<summary>💡 点击查看提示</summary>
all
</details>

<details>
<summary>✅ 点击查看答案</summary>
答案: `ls -a`

解释: `ls -a` 显示所有文件，包括以.开头的隐藏文件
</details>

---

**题目3:**
如何回到家目录？

<details>
<summary>💡 点击查看提示</summary>
tilde符号
</details>

<details>
<summary>✅ 点击查看答案</summary>
答案: `cd ~` 或 `cd`

解释: `cd ~` 或简单的 `cd` 都能回到家目录
</details>

---

### 场景5: 生成速查表

**用户问题:**
> "生成一个Linux命令速查表，我要打印出来"

**Skill响应:**

正在生成速查表...

```bash
# 运行脚本生成速查表
python3 scripts/generate_cheatsheet.py assets/linux_cheatsheet.md
```

✅ 速查表已生成: `/root/.codebuddy/skills/linux-basics/assets/linux_cheatsheet.md`

**速查表包含:**
- 📁 文件与目录操作
- 📄 文件查看与编辑
- 🔍 搜索与过滤
- ⚙️ 系统管理
- 🔐 权限管理
- 🌐 网络操作
- 📦 压缩与解压
- ⌨️ 快捷键
- 🔄 命令历史
- 📝 重定向
- 💡 实用技巧

你可以：
1. 查看生成的速查表: `cat assets/linux_cheatsheet.md`
2. 转换为PDF格式（如果需要）
3. 打印出来贴在墙上随时查阅

---

### 场景6: 学习路线规划

**用户问题:**
> "我想系统学习Linux，有什么好的学习路线吗？"

**Skill响应:**

#### 🎯 Linux学习路线图

**阶段1: 生存级 (第1-2周)**
- 目标: 能在Linux中生存，完成基本操作
- 核心技能:
  - 理解Linux文件系统结构
  - 掌握基础导航命令 (`pwd`, `ls`, `cd`)
  - 学会文件/目录的基本操作 (`cp`, `mv`, `rm`, `mkdir`)
  - 查看文件内容 (`cat`, `less`, `head`, `tail`)

**每日学习计划:**
```bash
# 第1天: 文件系统导航
pwd                  # 我在哪？
ls                   # 这里有什么？
cd /home             # 去哪里？

# 第2天: 文件操作
touch file.txt        # 创建空文件
mkdir mydir           # 创建目录
cp file.txt backup/   # 复制文件
```

**自测问题:**
1. 如何回到家目录？
2. 如何查看隐藏文件？
3. 如何复制整个目录？

详细学习路线请查看: `references/learning_roadmap.md`

---

## 🛠️ Skill工具使用

### 1. 生成速查表

**命令:**
```bash
python3 scripts/generate_cheatsheet.py [输出路径]
```

**示例:**
```bash
# 生成到默认位置
python3 scripts/generate_cheatsheet.py

# 生成到指定位置
python3 scripts/generate_cheatsheet.py /workspace/linux_cheatsheet.md
```

---

### 2. 生成练习题

**命令:**
```bash
python3 scripts/practice_generator.py [输出路径] [难度] [题目数量]
```

**难度选项:**
- `基础级`
- `进阶级`
- `高级级`
- `None` (混合所有难度)

**示例:**
```bash
# 交互模式
python3 scripts/practice_generator.py

# 生成基础级练习题
python3 scripts/practice_generator.py /workspace/practice_basic.md 基础级 5

# 生成所有难度的练习题
python3 scripts/practice_generator.py /workspace/practice_all.md
```

---

## 📖 参考文档

### 1. 命令参考手册
**位置:** `references/command_reference.md`

**内容:**
- 所有常用命令的详细说明
- 每个选项的解释和示例
- 实用技巧和最佳实践

**使用:**
```bash
cat references/command_reference.md
```

---

### 2. 常见错误解答
**位置:** `references/common_errors.md`

**内容:**
- 12+ 常见错误及解决方案
- 权限相关错误
- 文件与目录错误
- 命令相关错误
- 磁盘空间错误
- 网络相关错误

**使用:**
```bash
cat references/common_errors.md
```

---

### 3. 学习路线图
**位置:** `references/learning_roadmap.md`

**内容:**
- 4个阶段的学习路径（生存级 → 专家级）
- 每周学习计划模板
- 技能检查清单
- 30天挑战计划

**使用:**
```bash
cat references/learning_roadmap.md
```

---

## 💡 教学建议

### 对于学习者

1. **循序渐进** - 不要试图一次性学会所有命令
2. **多实践** - 在虚拟机或测试环境尝试每个命令
3. **使用速查表** - 打印出来贴在墙上
4. **做练习** - 定期测试自己的理解
5. **教别人** - 教学相长，教别人能加深理解

### 对于教学者

1. **结合实际场景** - 不要只讲命令语法，要讲使用场景
2. **提供示例** - 每个命令都要有实用示例
3. **解释错误** - 教会学生如何读懂错误信息
4. **鼓励探索** - 鼓励学生自己查看 `man` 和 `--help`
5. **安全第一** - 强调危险命令（如 `rm -rf /`）

---

## 🎓 学习检查点

### 基础级检查点
- [ ] 能在命令行中自由导航
- [ ] 能创建、复制、移动、删除文件和目录
- [ ] 能查看文件内容
- [ ] 理解绝对路径和相对路径

### 进阶级检查点
- [ ] 能使用 `grep` 和 `find` 搜索
- [ ] 能使用管道符组合命令
- [ ] 理解文件权限 (rwx, 755, 644)
- [ ] 能查看系统信息 (`ps`, `df`, `du`)

### 高级级检查点
- [ ] 能编写简单的Shell脚本
- [ ] 能管理进程和系统服务
- [ ] 能配置网络和使用 `ssh`
- [ ] 能进行系统监控和故障排查

---

## 🚀 开始学习

**第一步:** 查看完整命令参考
```bash
cat references/command_reference.md
```

**第二步:** 生成速查表并打印
```bash
python3 scripts/generate_cheatsheet.py
```

**第三步:** 做练习题测试理解
```bash
python3 scripts/practice_generator.py
```

**第四步:** 查看学习路线图
```bash
cat references/learning_roadmap.md
```

**第五步:** 开始每天练习！

---

**记住:** Linux学习的关键是**多实践**！不要害怕犯错，勇于尝试（在测试环境中）。

有问题随时问我！🐧
