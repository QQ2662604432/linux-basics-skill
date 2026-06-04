# Linux命令完整参考手册

本文档提供Linux常用命令的详细参考，按功能分类。

## 📌 如何使用本文档

- **命令语法:** `命令 [选项] [参数]`
- **常用选项:** 标注 ⭐ 的是最常用选项
- **示例:** 每个命令都配有实用示例
- **提示:** 注意 ⚠️ 的危险命令

---

## 1. 文件与目录操作

### `ls` - 列出目录内容
**功能:** 显示目录中的文件和子目录

**常用选项:**
- `-l` ⭐ : 详细列表格式（权限、所有者、大小、时间）
- `-a` ⭐ : 显示所有文件（包括隐藏文件，以.开头）
- `-h` ⭐ : 人类可读格式（KB, MB, GB）
- `-t` : 按修改时间排序
- `-r` : 反向排序
- `-R` : 递归列出子目录

**示例:**
```bash
ls                      # 列出当前目录
ls -l                   # 详细列表
ls -la                  # 详细列表含隐藏文件
ls -lh                  # 人类可读的文件大小
ls -lt                  # 按时间排序
ls /home/user           # 列出指定目录
```

---

### `cd` - 切换目录
**功能:** 改变当前工作目录

**特殊符号:**
- `~` : 家目录
- `.` : 当前目录
- `..` : 上级目录
- `-` : 上一个目录

**示例:**
```bash
cd /home/user/Documents    # 切换到绝对路径
cd ~/Downloads             # 切换到家目录下的Downloads
cd ..                      # 返回上级目录
cd -                       # 返回上一个目录
cd                         # 回到家目录（等同于 cd ~）
```

---

### `pwd` - 显示当前目录
**功能:** 打印当前工作目录的完整路径

**示例:**
```bash
pwd             # 输出: /home/user/Documents
```

---

### `mkdir` - 创建目录
**功能:** 创建新目录

**常用选项:**
- `-p` ⭐ : 递归创建目录（创建嵌套目录）
- `-v` : 显示创建过程

**示例:**
```bash
mkdir projects              # 创建单个目录
mkdir -p a/b/c             # 递归创建嵌套目录
mkdir dir1 dir2 dir3       # 同时创建多个目录
```

---

### `rmdir` - 删除空目录
**功能:** 删除空目录

**注意:** 只能删除空目录，如果要删除非空目录，使用 `rm -r`

**示例:**
```bash
rmdir empty_dir            # 删除空目录
```

---

### `rm` - 删除文件或目录
**功能:** 删除文件或目录

**常用选项:**
- `-r` ⭐ : 递归删除目录及其内容
- `-f` : 强制删除，不提示
- `-i` : 删除前逐一询问

**⚠️ 危险警告:**
```bash
rm -rf /                   # ❌ 删除整个系统！永远不要运行
rm -rf *                   # ❌ 删除当前目录所有内容
rm -rf .*                  # ❌ 可能删除上级目录
```

**安全实践:**
```bash
rm file.txt                 # 删除文件
rm -i *.txt                # 删除前询问
rm -r mydir                # 删除目录
rm -rf mydir               # 强制删除（小心！）
# 安全做法：先用 ls 确认，再替换 ls 为 rm
ls mydir/*                 # 先查看
rm mydir/*                 # 再删除
```

---

### `cp` - 复制文件或目录
**功能:** 复制文件或目录

**常用选项:**
- `-r` ⭐ : 递归复制目录
- `-i` : 覆盖前询问
- `-v` : 显示复制过程
- `-p` : 保留文件属性（权限、时间戳）

**示例:**
```bash
cp file.txt file_backup.txt     # 复制文件
cp file.txt /backup/            # 复制到目录
cp -r src_dir dest_dir         # 复制目录
cp -v *.txt /backup/           # 复制并显示详情
```

---

### `mv` - 移动或重命名文件
**功能:** 移动文件/目录，或重命名

**常用选项:**
- `-i` : 覆盖前询问
- `-v` : 显示移动过程

**示例:**
```bash
mv old.txt new.txt             # 重命名文件
mv file.txt /tmp/              # 移动文件到目录
mv dir1 dir2                   # 移动目录
mv file1.txt file2.txt /backup/  # 移动多个文件
```

---

### `touch` - 创建空文件或更新时间戳
**功能:** 创建空文件，或更新文件的时间戳

**示例:**
```bash
touch file.txt                  # 创建空文件
touch file1.txt file2.txt      # 创建多个文件
touch -t 202401011200 file.txt # 设置指定时间戳
```

---

## 2. 文件查看与编辑

### `cat` - 查看文件内容
**功能:** 连接文件并打印到标准输出

**常用选项:**
- `-n` : 显示行号
- `-b` : 显示行号（忽略空行）

**示例:**
```bash
cat file.txt                   # 显示整个文件
cat file1.txt file2.txt       # 连接多个文件并显示
cat -n file.txt               # 显示行号
cat file.txt | less            # 配合less分页查看
```

---

### `less` - 分页查看文件
**功能:** 分页查看文件内容（推荐替代 `more`）

**常用操作（在less中）:**
- `q` : 退出
- `空格` : 下一页
- `b` : 上一页
- `上下键` : 逐行滚动
- `/keyword` : 搜索
- `n` : 下一个搜索结果
- `N` : 上一个搜索结果
- `g` : 跳到文件开头
- `G` : 跳到文件末尾

**示例:**
```bash
less file.txt                  # 分页查看
less /var/log/syslog           # 查看日志
```

---

### `head` - 查看文件头部
**功能:** 显示文件的开头部分（默认10行）

**常用选项:**
- `-n` ⭐ : 指定显示行数

**示例:**
```bash
head file.txt                  # 显示前10行
head -n 20 file.txt           # 显示前20行
head -n 5 file1.txt file2.txt # 显示多个文件的前5行
```

---

### `tail` - 查看文件尾部
**功能:** 显示文件的末尾部分（默认10行）

**常用选项:**
- `-n` ⭐ : 指定显示行数
- `-f` ⭐ : 实时追踪文件变化（常用于查看日志）

**示例:**
```bash
tail file.txt                  # 显示后10行
tail -n 20 file.txt           # 显示后20行
tail -f /var/log/syslog       # 实时查看日志
tail -f file.txt | grep error # 实时查看并过滤
```

---

### `nano` - 简易文本编辑器
**功能:** 适合新手的文本编辑器

**常用快捷键:**
- `Ctrl + O` : 保存（Write Out）
- `Ctrl + X` : 退出
- `Ctrl + K` : 剪切当前行
- `Ctrl + U` : 粘贴
- `Ctrl + W` : 搜索
- `Ctrl + G` : 查看帮助

**示例:**
```bash
nano file.txt                 # 编辑文件
```

---

### `vim` / `vi` - 高级文本编辑器
**功能:** 功能强大的文本编辑器（学习曲线陡峭）

**模式:**
1. **普通模式:** 默认模式，可以执行命令
2. **插入模式:** 编辑文本（按 `i` 进入）
3. **命令模式:** 执行保存、退出等命令（按 `:` 进入）

**常用命令:**
- `i` : 进入插入模式
- `Esc` : 返回普通模式
- `:w` : 保存
- `:q` : 退出
- `:wq` : 保存并退出
- `:q!` : 强制退出不保存
- `dd` : 删除当前行
- `yy` : 复制当前行
- `p` : 粘贴

**示例:**
```bash
vim file.txt                  # 用vim编辑文件
```

---

## 3. 文件搜索与过滤

### `find` - 搜索文件
**功能:** 在目录树中搜索文件

**常用选项:**
- `-name` ⭐ : 按名称搜索（区分大小写）
- `-iname` : 按名称搜索（不区分大小写）
- `-type` : 按类型搜索（f=文件, d=目录）
- `-size` : 按大小搜索
- `-mtime` : 按修改时间搜索
- `-exec` : 对搜索结果执行命令

**示例:**
```bash
find . -name "*.txt"                 # 当前目录查找txt文件
find /home -type f -name "*.log"   # 查找普通文件
find . -type d -name "test"         # 查找目录
find . -size +100M                  # 查找大于100MB的文件
find . -mtime -7                    # 查找7天内修改的文件
find . -name "*.tmp" -delete        # 查找并删除
find . -name "*.txt" -exec cp {} /backup/ \;  # 查找并复制
```

---

### `grep` - 文本搜索
**功能:** 在文件中搜索指定的文本模式（支持正则表达式）

**常用选项:**
- `-i` ⭐ : 忽略大小写
- `-r` ⭐ : 递归搜索目录
- `-n` ⭐ : 显示行号
- `-v` : 反向匹配（显示不匹配的行）
- `-E` : 使用扩展正则表达式
- `--color` : 高亮显示匹配

**示例:**
```bash
grep "error" file.txt                 # 在文件中搜索
grep -r "TODO" .                     # 递归搜索目录
grep -i "error" file.txt             # 忽略大小写
grep -n "error" file.txt             # 显示行号
grep -v "success" file.txt           # 显示不包含success的行
grep -E "error|warn" file.txt       # 搜索error或warn
ps aux | grep python                 # 配合管道搜索进程
```

---

### `|` (管道符) - 命令组合
**功能:** 将前一个命令的输出作为后一个命令的输入

**示例:**
```bash
ls -l | grep ".txt"                  # 列出文件并过滤
cat file.txt | head -n 5             # 查看前5行
ps aux | grep python | wc -l         # 统计python进程数
find . -name "*.py" | xargs wc -l   # 统计所有py文件的行数
```

---

### `wc` - 统计行数、字数、字节数
**功能:** 统计文件的行数、单词数、字节数

**常用选项:**
- `-l` ⭐ : 只显示行数
- `-w` : 只显示单词数
- `-c` : 只显示字节数

**示例:**
```bash
wc file.txt                      # 显示行数、单词数、字节数
wc -l file.txt                  # 只显示行数
find . -name "*.py" | xargs wc -l  # 统计所有py文件的总行数
```

---

### `sort` - 排序
**功能:** 对文本行进行排序

**常用选项:**
- `-n` : 按数字排序
- `-r` : 反向排序
- `-u` : 去重

**示例:**
```bash
sort file.txt                   # 按字母排序
sort -n numbers.txt            # 按数字排序
sort -r file.txt               # 反向排序
sort file.txt | uniq           # 排序后去重
```

---

### `uniq` - 去重
**功能:** 去除重复的行（需要先排序）

**常用选项:**
- `-c` : 显示每行出现的次数
- `-d` : 只显示重复的行

**示例:**
```bash
sort file.txt | uniq           # 去重
sort file.txt | uniq -c        # 去重并显示计数
```

---

## 4. 系统信息与管理

### `ps` - 查看进程
**功能:** 显示当前进程的状态

**常用选项:**
- `aux` ⭐ : 显示所有用户的进程（最常用）

**示例:**
```bash
ps                 # 显示当前终端的进程
ps aux             # 显示所有进程
ps -ef             # 完整格式显示
ps aux | grep python  # 查找python进程
```

---

### `top` - 实时监控系统
**功能:** 动态显示进程信息和系统资源使用

**常用操作（在top中）:**
- `q` : 退出
- `P` : 按CPU使用率排序
- `M` : 按内存使用率排序
- `k` : 杀死进程
- `h` : 查看帮助

**示例:**
```bash
top                  # 启动实时监控
top -u user          # 只显示指定用户的进程
```

---

### `htop` - 更友好的系统监控
**功能:** `top`的增强版（可能需要安装）

**示例:**
```bash
htop                 # 启动（如果已安装）
```

---

### `df` - 磁盘空间使用
**功能:** 显示文件系统的磁盘空间使用情况

**常用选项:**
- `-h` ⭐ : 人类可读格式

**示例:**
```bash
df                   # 显示磁盘使用
df -h                # 人类可读格式
df -h /home          # 查看指定目录的磁盘使用
```

---

### `du` - 目录空间使用
**功能:** 显示目录或文件的磁盘使用情况

**常用选项:**
- `-h` ⭐ : 人类可读格式
- `-s` : 只显示总计

**示例:**
```bash
du                   # 显示当前目录各子目录大小
du -h                # 人类可读格式
du -sh /home         # 显示目录总大小
du -h --max-depth=1  # 只显示一级子目录
```

---

### `free` - 内存使用
**功能:** 显示系统内存使用情况

**常用选项:**
- `-h` ⭐ : 人类可读格式

**示例:**
```bash
free                 # 显示内存使用
free -h              # 人类可读格式
free -m              # 以MB为单位
```

---

### `uname` - 系统信息
**功能:** 显示系统信息

**常用选项:**
- `-a` ⭐ : 显示所有信息

**示例:**
```bash
uname                # 显示内核名称
uname -a             # 显示所有系统信息
uname -r             # 显示内核版本
```

---

### `whoami` - 当前用户
**功能:** 显示当前用户名

**示例:**
```bash
whoami               # 输出: username
```

---

### `history` - 命令历史
**功能:** 显示执行过的命令历史

**示例:**
```bash
history              # 显示所有历史命令
history | grep ssh   # 搜索历史中的ssh命令
!n                   # 执行历史中第n条命令
!!                   # 执行上一条命令
```

---

## 5. 权限管理

### `chmod` - 修改权限
**功能:** 改变文件或目录的权限

**权限数字:**
- `4` = read (r)
- `2` = write (w)
- `1` = execute (x)

**常用权限:**
- `755` ⭐ : rwxr-xr-x (所有者全权限，其他人读+执行）
- `644` ⭐ : rw-r--r-- (所有者读写，其他人只读）
- `700` : rwx------ (只有所有者有全权限）

**示例:**
```bash
chmod 755 script.sh              # 设置权限为755
chmod 644 file.txt               # 设置权限为644
chmod +x script.sh               # 添加执行权限
chmod -x script.sh               # 移除执行权限
chmod u+x file.txt               # 给所有者添加执行权限
```

---

### `chown` - 修改所有者
**功能:** 改变文件或目录的所有者和组

**示例:**
```bash
sudo chown user:group file.txt   # 修改所有者和组
sudo chown user file.txt         # 只修改所有者
sudo chown -R user:group dir/   # 递归修改目录
```

---

### `sudo` - 超级用户权限
**功能:** 以超级用户身份执行命令

**示例:**
```bash
sudo apt update                  # 以管理员权限运行
sudo !!                         # 用sudo重新运行上一条命令
sudo -i                          # 切换到root用户
sudo -u user command             # 以指定用户身份运行
```

---

### `su` - 切换用户
**功能:** 切换用户身份

**示例:**
```bash
su                               # 切换到root（需要root密码）
su - user                        # 切换到指定用户（加载环境变量）
```

---

## 6. 网络操作

### `ping` - 测试网络连接
**功能:** 测试与远程主机的网络连接

**常用选项:**
- `-c` : 指定发送次数

**示例:**
```bash
ping google.com                  # 持续ping
ping -c 4 8.8.8.8             # ping 4次
```

---

### `curl` - 传输数据
**功能:** 使用URL语法传输数据

**常用选项:**
- `-O` ⭐ : 下载文件（使用远程文件名）
- `-o` : 下载文件（指定本地文件名）
- `-I` : 只显示响应头

**示例:**
```bash
curl https://example.com                 # 获取网页内容
curl -O https://example.com/file.zip    # 下载文件
curl -I https://example.com              # 查看响应头
```

---

### `wget` - 下载文件
**功能:** 从网络下载文件

**示例:**
```bash
wget https://example.com/file.zip       # 下载文件
wget -c https://example.com/file.zip   # 断点续传
```

---

### `ssh` - 远程登录
**功能:** 安全地远程登录到另一台计算机

**常用选项:**
- `-p` : 指定端口
- `-i` : 指定私钥文件

**示例:**
```bash
ssh user@192.168.1.100                # SSH连接
ssh -p 2222 user@host                  # 指定端口
ssh -i ~/.ssh/id_rsa user@host        # 使用密钥登录
```

---

### `scp` - 远程复制文件
**功能:** 通过SSH在安全地在本地和远程主机之间复制文件

**示例:**
```bash
scp file.txt user@remote:/path/        # 上传文件
scp user@remote:/path/file.txt .       # 下载文件
scp -r dir/ user@remote:/path/        # 上传目录
```

---

### `ip` - 网络配置（现代）
**功能:** 显示或管理路由、设备、策略路由和隧道

**示例:**
```bash
ip addr show                  # 显示网络接口
ip route show                 # 显示路由表
ip addr add 192.168.1.100/24 dev eth0  # 添加IP地址
```

---

### `netstat` - 网络统计（传统）
**功能:** 显示网络连接、路由表、接口统计等

**常用选项:**
- `-tuln` ⭐ : 显示监听的TCP/UDP端口

**示例:**
```bash
netstat -tuln                 # 查看监听端口
netstat -an                    # 显示所有连接
netstat -r                     # 显示路由表
```

---

## 7. 压缩与解压

### `tar` - 打包与压缩
**功能:** 将多个文件打包成一个归档文件，可选压缩

**常用选项:**
- `c` ⭐ : create (创建）
- `x` ⭐ : extract (解压）
- `z` ⭐ : gzip压缩
- `v` : verbose (显示详情）
- `f` ⭐ : file (指定文件名）
- `C` : 指定解压目录

**示例:**
```bash
tar -czvf archive.tar.gz dir/     # 压缩目录为tar.gz
tar -xzvf archive.tar.gz          # 解压tar.gz
tar -xzvf archive.tar.gz -C /target/  # 解压到指定目录
tar -cvf archive.tar dir/         # 只打包不压缩
```

**参数记忆法:**
- **c**reate
- e**x**tract
- **z**ip (gzip)
- **v**erbose
- **f**ile

---

### `zip` / `unzip` - ZIP压缩
**功能:** 创建和解压ZIP文件

**示例:**
```bash
zip -r archive.zip dir/          # 压缩为zip
unzip archive.zip                # 解压zip
unzip archive.zip -d /target/    # 解压到指定目录
```

---

## 8. 输入输出重定向

### 重定向符号

| 符号 | 功能 | 示例 |
|------|------|------|
| `>`  | 输出重定向（覆盖） | `ls > files.txt` |
| `>>` | 输出重定向（追加） | `echo "new" >> file.txt` |
| `2>` | 错误输出重定向 | `command 2> error.log` |
| `&>` | 标准输出和错误输出 | `command &> output.log` |
| `<`  | 输入重定向 | `sort < file.txt` |
| `\|` | 管道（传递输出） | `cat file.txt \| grep "test"` |

**示例:**
```bash
ls > files.txt                   # 输出到文件（覆盖）
ls >> files.txt                  # 输出到文件（追加）
command 2> error.log             # 错误输出到文件
command < input.txt              # 从文件读取输入
cat file.txt | grep "error"      # 管道传递
```

---

## 9. 快捷键

### Bash快捷键

| 快捷键 | 功能 |
|--------|------|
| `Tab` | 自动补全命令或文件名 |
| `Ctrl + C` | 终止当前命令 |
| `Ctrl + Z` | 暂停当前命令（可用`fg`恢复） |
| `Ctrl + D` | 退出当前终端（EOF） |
| `Ctrl + L` | 清屏（等同于`clear`） |
| `Ctrl + A` | 光标移到行首 |
| `Ctrl + E` | 光标移到行尾 |
| `Ctrl + K` | 删除光标到行尾 |
| `Ctrl + U` | 删除光标到行首 |
| `Ctrl + W` | 删除前一个单词 |
| `Alt + D` | 删除后一个单词 |
| `Ctrl + R` | 搜索历史命令（反向搜索） |
| `Ctrl + S` | 搜索历史命令（正向搜索） |
| `Ctrl + P` | 上一条命令（等同于上箭头） |
| `Ctrl + N` | 下一条命令（等同于下箭头） |

---

## 10. 特殊符号和通配符

### 通配符

| 符号 | 功能 | 示例 |
|------|------|------|
| `*` | 匹配任意长度的任意字符 | `*.txt` 匹配所有txt文件 |
| `?` | 匹配单个字符 | `file?.txt` 匹配 file1.txt, fileA.txt |
| `[]` | 匹配括号内的任意一个字符 | `file[123].txt` 匹配 file1.txt, file2.txt, file3.txt |
| `[!]` | 不匹配括号内的字符 | `file[!123].txt` 匹配除了file1/2/3.txt之外的 |
| `{}` | 生成序列 | `{1..5}` 生成 1 2 3 4 5 |

**示例:**
```bash
ls *.txt              # 列出所有txt文件
rm file?.txt          # 删除 file1.txt, fileA.txt 等
cp file[123].txt /backup/  # 复制指定文件
echo {1..10}          # 输出: 1 2 3 4 5 6 7 8 9 10
```

---

## 💡 实用技巧

### 1. 命令组合
```bash
# 查找并删除
find . -name "*.tmp" -delete

# 查找并压缩
tar -czvf backup.tar.gz $(find . -name "*.txt")

# 批量重命名
for f in *.jpg; do mv "$f" "${f%.jpg}.png"; done
```

### 2. 使用别名
```bash
# 在 ~/.bashrc 或 ~/.zshrc 中添加
alias ll='ls -alF'
alias la='ls -A'
alias ..='cd ..'
alias ...='cd ../..'
```

### 3. 快速定位命令
```bash
which python         # 查找命令位置 => /usr/bin/python
whereis python       # 查找命令、源码、手册页位置
locate filename      # 快速查找文件（需要先运行 updatedb）
```

### 4. 查看命令帮助
```bash
command --help      # 大多数命令支持
man command         # 查看手册页
info command        # 更详细的文档
whatis command      # 简短描述
```

---

## 📚 进一步学习

- 练习使用每个命令的不同选项
- 组合多个命令解决复杂问题
- 学习Shell脚本编写
- 了解正则表达式

**记住:** 实践是最好的老师！多尝试、多犯错、多总结。
