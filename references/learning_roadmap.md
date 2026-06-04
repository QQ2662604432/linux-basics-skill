# Linux学习路线图

本文档为Linux初学者提供结构化的学习路径，从零基础到熟练使用。

## 🎯 学习目标分层

### 阶段1: 生存级 (第1-2周)
**目标:** 能在Linux中生存，完成基本操作

#### 核心技能
- [ ] 理解Linux文件系统结构
- [ ] 掌握基础导航命令 (`pwd`, `ls`, `cd`)
- [ ] 学会文件/目录的基本操作 (`cp`, `mv`, `rm`, `mkdir`)
- [ ] 查看文件内容 (`cat`, `less`, `head`, `tail`)
- [ ] 理解绝对路径 vs 相对路径

#### 学习清单
```bash
# 第1天: 文件系统导航
pwd                  # 我在哪？
ls                   # 这里有什么？
ls -la               # 详细列表
cd /home             # 去哪里？
cd ~                 # 回家
cd ..                # 返回上级

# 第2天: 文件操作
touch file.txt        # 创建空文件
mkdir mydir           # 创建目录
cp file.txt backup/   # 复制文件
mv file.txt newname.txt  # 重命名/移动
rm file.txt          # 删除文件
rmdir emptydir       # 删除空目录

# 第3-7天: 练习、练习、练习
# 每天完成10个文件操作任务
```

#### 自测问题
1. 如何回到家目录？(答: `cd` 或 `cd ~`)
2. 如何查看隐藏文件？(答: `ls -a`)
3. 如何复制整个目录？(答: `cp -r`)
4. 相对路径和绝对路径的区别？
5. 如何删除一个非空目录？(答: `rm -r`)

---

### 阶段2: 进阶级 (第3-4周)
**目标:** 能高效使用Linux，理解权限和搜索

#### 核心技能
- [ ] 文件搜索 (`find`, `locate`)
- [ ] 文本搜索 (`grep`)
- [ ] 理解和使用管道符 (`|`)
- [ ] 文件权限管理 (`chmod`, `chown`, `sudo`)
- [ ] 系统信息查看 (`ps`, `top`, `df`, `du`, `free`)
- [ ] 重定向和管道 (`>`, `>>`, `2>`, `|`)

#### 学习清单
```bash
# 第1周: 搜索和过滤
find . -name "*.txt"              # 查找文件
grep "error" log.txt              # 搜索文本
grep -r "TODO" .                 # 递归搜索
ls -l | grep ".py"               # 组合命令

# 第2周: 权限和系统
chmod 755 script.sh              # 修改权限
sudo apt update                  # 管理员权限
ps aux | grep python             # 查找进程
df -h                           # 磁盘使用
du -sh *                        # 目录大小
```

#### 实战项目
1. **项目1:** 写一个简单的备份脚本
   - 创建目录 `backup/`
   - 复制所有 `.txt` 文件到 `backup/`
   - 生成备份日志

2. **项目2:** 系统监控脚本
   - 检查磁盘使用率
   - 检查内存使用率
   - 输出到日志文件

#### 自测问题
1. `chmod 755` 是什么意思？
2. 如何查找大于100MB的文件？
3. 管道符的作用是什么？
4. 如何查看系统的内存使用情况？
5. `sudo` 和 `su` 的区别？

---

### 阶段3: 熟练级 (第5-8周)
**目标:** 能编写脚本，自动化任务，理解系统管理

#### 核心技能
- [ ] Shell脚本编写 (变量、循环、条件)
- [ ] 正则表达式基础
- [ ] 进程管理 (`kill`, `nohup`, `&`)
- [ ] 软件包管理 (`apt`/`yum`/`dnf`)
- [ ] 网络基础 (`ssh`, `scp`, `curl`, `wget`)
- [ ] 压缩和归档 (`tar`, `zip`)
- [ ] 环境变量和配置文件

#### 学习清单
```bash
# Shell脚本基础
#!/bin/bash
for file in *.txt; do
    echo "Processing $file"
    cp "$file" backup/
done

# 网络操作
ssh user@remote-server
scp file.txt user@remote:/path/
curl -O https://example.com/file.zip

# 软件管理 (Ubuntu/Debian)
sudo apt update
sudo apt install python3
sudo apt remove package_name

# 进程管理
command &           # 后台运行
nohup command &     # 退出终端继续运行
kill PID            # 终止进程
ps aux | grep cmd   # 查找进程
```

#### 实战项目
1. **项目3:** 日志分析脚本
   - 分析Web服务器日志
   - 统计访问量最高的IP
   - 生成日报

2. **项目4:** 自动化备份系统
   - 每天自动备份指定目录
   - 保留最近7天的备份
   - 发送邮件通知

#### 自测问题
1. 如何使脚本在后台运行？
2. `tar -czvf` 各参数什么意思？
3. 如何查看环境变量？
4. Shell脚本中 `$?` 是什么意思？
5. 如何设置定时任务（crontab）？

---

### 阶段4: 专家级 (第9-12周及以上)
**目标:** 深入理解Linux，能进行系统管理和故障排查

#### 核心技能
- [ ] 系统服务管理 (`systemd`, `systemctl`)
- [ ] 磁盘管理 (`fdisk`, `mount`, `LVM`)
- [ ] 网络配置和故障排查 (`ip`, `netstat`, `tcpdump`)
- [ ] 性能监控和优化
- [ ] 安全管理 (防火墙、SELinux、审计)
- [ ] 编译内核和驱动（可选）
- [ ] 容器技术基础 (Docker)

#### 学习清单
```bash
# 系统服务
sudo systemctl start nginx
sudo systemctl enable nginx
sudo systemctl status nginx

# 磁盘管理
sudo fdisk -l
sudo mkfs.ext4 /dev/sdb1
sudo mount /dev/sdb1 /mnt

# 网络配置
ip addr show
sudo ip addr add 192.168.1.100/24 dev eth0
ping -c 4 8.8.8.8
netstat -tuln

# 防火墙
sudo ufw enable
sudo ufw allow 22
sudo ufw status
```

#### 实战项目
1. **项目5:** 搭建Web服务器
   - 安装 Nginx
   - 配置虚拟主机
   - 配置SSL证书
   - 设置防火墙规则

2. **项目6:** 系统监控和告警
   - 监控CPU、内存、磁盘
   - 超过阈值发送告警
   - 生成性能报告

---

## 📚 推荐学习资源

### 在线教程
1. [Linux Journey](https://linuxjourney.com/) - 互动式学习
2. [The Linux Command Line](http://linuxcommand.org/) - 免费电子书
3. [OverTheWire Bandit](https://overthewire.org/wargames/bandit/) - 通过游戏学习

### 视频课程
1. Linux Foundation - Introduction to Linux (免费)
2. Udemy - Linux Command Line Basics
3. YouTube - Learn Linux TV

### 书籍
1. 《The Linux Command Line》 - William Shotts
2. 《Linux系统管理技术手册》 - Evi Nemeth
3. 《鸟哥的Linux私房菜》 - 鸟哥（中文经典）

### 练习平台
1. [Codecademy - Learn the Command Line](https://www.codecademy.com/learn/learn-the-command-line)
2. [Linux Survival](https://linuxsurvival.com/)
3. 自己搭建虚拟机练习（推荐VirtualBox + Ubuntu）

---

## 🎯 每周学习计划模板

### 第1-4周 (基础生存)
```
周一-周三: 理论学习和命令练习
周四-周五: 完成实战小任务
周末: 复习本周内容，做自测题
```

### 第5-8周 (脚本和服务)
```
周一-周二: 学习Shell脚本
周三-周四: 实战项目
周五: 学习系统服务管理
周末: 搭建自己的服务器
```

### 第9-12周 (系统管理)
```
周一-周三: 深入学习系统管理
周四-周五: 实战项目
周末: 故障排查练习
```

---

## ✅ 技能检查清单

### 基础技能 (必须掌握)
- [ ] 能在命令行中自由导航
- [ ] 能创建、复制、移动、删除文件和目录
- [ ] 能查看和编辑文件
- [ ] 理解文件权限 (rwx, 755, 644)
- [ ] 能使用 `grep` 和 `find` 搜索
- [ ] 能使用管道符组合命令

### 进阶技能 (重要)
- [ ] 能编写简单的Shell脚本
- [ ] 能管理进程 (启动、停止、后台运行)
- [ ] 能管理系统服务 (systemctl)
- [ ] 能配置网络基础设置
- [ ] 能使用 `ssh` 远程登录
- [ ] 能安装和卸载软件包

### 高级技能 (加分项)
- [ ] 能进行系统性能监控和优化
- [ ] 能配置防火墙和安全策略
- [ ] 能进行磁盘管理和LVM操作
- [ ] 能编译和安装软件从源码
- [ ] 能使用容器技术 (Docker)
- [ ] 能进行系统故障排查

---

## 💡 学习技巧

### 1. **每天练习**
- 哪怕只练15分钟，也比一周练一次3小时效果好
- 在实际项目中应用学到的命令

### 2. **使用别名提高效率**
```bash
# 在 ~/.bashrc 或 ~/.zshrc 中添加
alias ll='ls -alF'
alias la='ls -A'
alias ..='cd ..'
```

### 3. **阅读手册页**
```bash
man command       # 查看命令手册
command --help   # 快速查看帮助
info command     # 更详细的文档
```

### 4. **加入社区**
- Stack Overflow - 提问和回答问题
- Reddit - r/linux, r/commandline
- Linux中国 - 中文社区

### 5. **教学相长**
- 写博客分享学习心得
- 教别人你学到的命令
- 参与开源项目

---

## 🚀 30天挑战计划

### Week 1: 文件系统生存
**Day 1-2:** `pwd`, `ls`, `cd`
**Day 3-4:** `touch`, `mkdir`, `cp`, `mv`, `rm`
**Day 5-7:** 综合练习，完成文件管理任务

### Week 2: 文件内容操作
**Day 8-9:** `cat`, `less`, `head`, `tail`
**Day 10-11:** `nano`/`vim` 编辑器
**Day 12-14:** 文本处理基础

### Week 3: 搜索和系统
**Day 15-16:** `find`, `grep`
**Day 17-18:** `ps`, `top`, `df`, `du`
**Day 19-21:** 权限管理 `chmod`, `chown`

### Week 4: 脚本和自动化
**Day 22-24:** Shell脚本基础
**Day 25-26:** 管道符和重定向
**Day 27-30:** 综合项目 - 写一个简单的系统监控脚本

---

## 📊 进度追踪

| 周次 | 主题 | 掌握程度 (1-10) | 备注 |
|------|------|------------------|------|
| 1    | 基础导航 | □□□□□□□□□□ |      |
| 2    | 文件操作 | □□□□□□□□□□ |      |
| 3    | 搜索过滤 | □□□□□□□□□□ |      |
| 4    | 权限管理 | □□□□□□□□□□ |      |
| 5-6  | Shell脚本 | □□□□□□□□□□ |      |
| 7-8  | 系统管理 | □□□□□□□□□□ |      |
| 9-10 | 网络服务 | □□□□□□□□□□ |      |
| 11-12| 高级主题 | □□□□□□□□□□ |      |

---

**记住:** Linux学习是一个持续的过程，不要急于求成。每天进步一点点，30天后你会惊讶于自己的成长！

**开始你的Linux之旅吧！** 🐧
