# Linux 基础指令教学 Skill

专为 Linux 萌新打造的互动式教学技能包！🐧

## 🎯 核心理念

**"不用背命令，知道有这个命令就行！"** —— 在 AI 时代，我们不需要死记硬背，只需要知道某个功能存在，具体用法问 AI 就行！

## ✨ 特色功能

### 🎮 Minecraft 类比教学
- 命令方块 = 终端
- 坐标 = 路径  
- 创造/生存模式 = root/普通用户
- MC 玩家秒懂 Linux！

### 🤖 AI 辅助学习
- 不用背命令，遇到问题就问 AI
- 提供"只知道存在"速查表
- 7大类别快速参考

### 📚 完整教学内容
- **36+ 基础命令**：从 `ls` 到 `docker`
- **8大参考文档**：从入门到进阶
- **萌新问题 TOP 20**：覆盖 90% 新手会遇到的情况
- **3个难度练习题**：边学边练

## 📦 技能内容

```
linux-basics/
├── SKILL.md                          # 主教学文档
├── README.md                         # 本文件
├── scripts/
│   ├── generate_cheatsheet.py      # 命令速查表生成器
│   └── practice_generator.py       # 练习题生成器
├── references/
│   ├── command_reference.md        # 完整命令参考
│   ├── common_errors.md            # 常见错误 + 萌新问题TOP 20
│   ├── learning_roadmap.md         # 学习路线图
│   ├── usage_examples.md           # 使用场景示例
│   ├── ai-assisted-learning.md     # AI辅助学习教程
│   ├── minecraft-analogy.md        # Minecraft类比教学
│   ├── terminal-multiplexing-docker.md  # 终端复用+Docker
│   ├── server-management.md        # 服务器配置+宝塔面板
│   └── cloud-firewall-ipv6-domain.md    # 云防火墙+IPv6+域名
└── assets/
    ├── quick-start-guide.md         # 5分钟快速上手
    └── linux_cheatsheet.md         # 打印友好的命令速查表
```

## 🚀 快速开始

### 1. 基础命令学习
```bash
# 查看文件列表
ls -la

# 查看文件内容
cat filename.txt

# 创建文件
touch newfile.txt

# 复制文件
cp source.txt dest.txt

# 移动/重命名文件
mv old.txt new.txt

# 删除文件（小心使用！）
rm file.txt
```

### 2. 权限管理
```bash
# 给文件添加执行权限
chmod +x script.sh

# 修改文件所有者
sudo chown user:user file.txt

# 以管理员身份执行命令
sudo command
```

### 3. 系统信息
```bash
# 查看磁盘使用
df -h

# 查看内存使用
free -h

# 查看进程
ps aux | grep process_name

# 实时查看系统状态
top
```

### 4. 网络工具
```bash
# 下载文件
wget https://example.com/file.zip
curl -O https://example.com/file.zip

# SSH连接
ssh user@hostname

# 传输文件
scp file.txt user@hostname:/path/
```

### 5. 高级功能
```bash
# tmux 终端复用（一个SSH多个终端）
tmux new -s session_name
tmux attach -t session_name

# Docker 基础
docker pull image_name
docker run -d --name container_name image_name
docker ps
```

## 🎓 学习路径

### 第1阶段：生存模式（1-7天）
- 学会 `ls`, `cd`, `pwd`, `cp`, `mv`, `rm`, `touch`
- 理解路径概念（绝对路径 vs 相对路径）
- 学会查看文件内容（`cat`, `less`, `head`, `tail`）

### 第2阶段：进阶模式（8-14天）
- 权限管理（`sudo`, `chmod`, `chown`）
- 文本处理（`grep`, `awk`, `sed`）
- 系统信息查看（`df`, `free`, `top`, `ps`）

### 第3阶段：熟练模式（15-21天）
- 网络工具（`curl`, `wget`, `ssh`, `scp`）
- 进程管理（`ps`, `kill`, `bg`, `fg`）
- 压缩解压（`tar`, `gzip`, `unzip`）

### 第4阶段：专家模式（22-30天）
- tmux 终端复用
- Docker 容器化
- 服务器配置管理
- 云防火墙配置

## 🔧 使用方式

### 方法1：直接调用 skill
```
/linux-basics
```

### 方法2：问 Linux 问题
```
怎么查看文件内容？
如何压缩文件？
tmux 怎么用？
怎么配置阿里云防火墙？
```

### 方法3：生成练习题
```bash
python3 scripts/practice_generator.py
```

### 方法4：生成速查表
```bash
python3 scripts/generate_cheatsheet.py
```

## 🚨 萌新问题 TOP 20

1. **Permission denied**（权限不够）
2. **路径问题**（找不着文件）
3. **误删文件**（`rm -rf` 悲剧）
4. **command not found**（命令没装）
5. **软件安装失败**
6. **服务启动失败**
7. **防火墙 blocking**
8. **环境变量不生效**
9. **磁盘满了**
10. **内存满了**
11. **域名解析失败**
12. **SSH 连不上**
13. **Docker 容器问题**
14. **中文乱码**
15. **软硬链接混淆**
16. **定时任务不执行**
17. **管道和重定向**
18. **压缩解压报错**
19. **用户和组权限**
20. **网络下载慢**

> 详细解决方案请查看 `references/common_errors.md`

## 🎮 Minecraft 玩家专属

如果你玩过 Minecraft，这些类比让你秒懂 Linux：

| Minecraft | Linux | 说明 |
|-----------|-------|------|
| 命令方块 | 终端 (Terminal) | 输入指令的地方 |
| 坐标 (XYZ) | 路径 (Path) | 你在哪里 |
| 创造模式 | root 用户 | 想干啥干啥 |
| 生存模式 | 普通用户 | 有限制 |
| 区块加载 | 进程 | 在运行的程序 |
| 红石电路 | 管道 (Pipe) | 连接功能 |

## 🤖 AI 辅助学习

### 传统教学 ❌
"背下这 100 个命令！"

### 我们的理念 ✅
"不用背！知道有这个命令就行，用的时候问 AI！"

### 示例：AI 怎么帮你
```
你：怎么查找大文件？

AI：用 find 命令！
find / -size +100M  # 查找大于100M的文件
find . -name "*.log" -size +50M  # 查找大于50M的log文件
```

## 📊 技能统计

- **总文件数**: 15个
- **总代码量**: 5000+ 行
- **教学场景**: 6大场景
- **命令覆盖**: 36+ 个基础命令
- **常见问题**: 20+ 个萌新问题
- **特殊功能**: Minecraft类比、AI辅助学习、终端复用、Docker、云防火墙、内网穿透、IPv6

## 🌟 适用人群

- ✅ 完全零基础的 Linux 萌新
- ✅ 会玩 Minecraft 的玩家（类比教学超好懂！）
- ✅ 不想背命令，想用 AI 辅助学习的人
- ✅ 需要快速上手 Linux 的开发者
- ✅ 想搭建服务器的小白

## 📖 参考资料

- [SKILL.md](./SKILL.md) - 主教学文档
- [AI 辅助学习教程](./references/ai-assisted-learning.md)
- [Minecraft 类比教学](./references/minecraft-analogy.md)
- [萌新问题 TOP 20](./references/common_errors.md)
- [学习路线图](./references/learning_roadmap.md)

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 🙏 致谢

感谢所有为 Linux 教学做出贡献的开发者们！

---

**Made with ❤️ for Linux 萌新们**
