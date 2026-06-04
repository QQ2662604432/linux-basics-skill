# 🌐 云厂商防火墙与网络配置实战

> **小白必看:** 云服务器端口不通？无公网IP？如何绑定域名？
> 
> 从零开始，手把手教你！

---

## 📋 概述：为什么需要配置防火墙？

### 问题场景

**场景1: 安装Nginx后无法访问**
```
1. 在服务器上安装Nginx
2. 本地浏览器访问 http://服务器IP
3. 无法访问！❌
4. 原因: 云厂商防火墙没有放行80端口！
```

**场景2: 家里电脑想从外网访问**
```
1. 家里电脑没有固定公网IP
2. 路由器拨号获得的是内网IP（10.x.x.x、172.16.x.x、192.168.x.x）
3. 外网无法访问家里电脑 ❌
4. 解决方案: 内网穿透！
```

**场景3: 想用域名访问服务器**
```
1. 购买域名（example.com）
2. 如何让域名指向服务器IP？
3. 如何配置IPv6？
4. 解决方案: DNS解析 + AAAA记录！
```

---

## 1️⃣ 云厂商防火墙配置

### 什么是安全组（防火墙）？

**简单理解:**
- 云厂商的"硬件防火墙"
- 在系统防火墙（firewalld/ufw）之外
- **必须配置** 才能从外网访问服务器！

**为什么需要？**
```
外网请求 → 云厂商防火墙（安全组） → 服务器系统防火墙 → 服务（Nginx等）
```

如果云厂商防火墙没有放行80端口 → 请求根本到不了服务器！

---

### 阿里云安全组配置

#### 第1步: 进入安全组管理

1. 登录阿里云控制台: https://ecs.console.aliyun.com/
2. 找到你的ECS实例 → 点击【更多】→ 【网络和安全组】→ 【安全组配置】
3. 点击【配置规则】

---

#### 第2步: 添加入方向规则

**点击【入方向】→ 【手动添加】**

| 参数 | 值 | 说明 |
|------|-----|------|
| **授权策略** | 允许 | 允许访问 |
| **优先级** | 1 | 数字越小优先级越高 |
| **协议类型** | TCP | 通常选择TCP |
| **端口范围** | 80/80 | 端口号（80 → 放行80端口） |
| **授权对象** | 0.0.0.0/0 | 允许所有IP访问（生产环境建议限制IP） |
| **描述** | HTTP | 备注（可选） |

**常用端口放行:**

| 端口 | 用途 | 说明 |
|------|------|------|
| `80` | HTTP | 网站访问 |
| `443` | HTTPS | SSL网站访问 |
| `22` | SSH | SSH连接（务必放行！） |
| `3389` | RDP | Windows远程桌面 |
| `8080` | 自定义 | 测试用端口 |
| `25565` | Minecraft | MC服务器 |

---

#### 第3步: 保存并测试

1. 点击【保存】
2. 等待规则生效（约5-10秒）
3. 测试访问: `http://你的服务器IP`

**如果还是无法访问:**
```bash
# 1. 检查Nginx是否运行
systemctl status nginx

# 2. 检查系统防火墙（以Ubuntu ufw为例）
sudo ufw status

# 如果状态是active，需要放行80端口
sudo ufw allow 80/tcp
sudo ufw reload
```

---

### 腾讯云安全组配置

#### 第1步: 进入安全组管理

1. 登录腾讯云控制台: https://console.cloud.tencect.com/cvm
2. 找到你的CVM实例 → 点击实例ID → 【安全组】标签
3. 点击【编辑规则】

---

#### 第2步: 添加入站规则

**点击【入站规则】→ 【添加规则】**

| 参数 | 值 | 说明 |
|------|-----|------|
| **类型** | 自定义 | 选择自定义 |
| **来源** | 0.0.0.0/0 | 允许所有IP（生产环境建议限制） |
| **协议端口** | TCP:80 | 端口号 |
| **策略** | 允许 | 允许访问 |
| **备注** | HTTP | 备注（可选） |

**常用端口放行:** （同阿里云）

---

#### 第3步: 保存并测试

1. 点击【完成】
2. 等待规则生效（约5-10秒）
3. 测试访问: `http://你的服务器IP`

---

### 华为云安全组配置

#### 第1步: 进入安全组管理

1. 登录华为云控制台: https://console.huaweicloud.com/
2. 找到你的ECS实例 → 【弹性云服务器】→ 点击实例名称
3. 【安全组】标签 → 点击安全组ID

---

#### 第2步: 添加入方向规则

**点击【入方向规则】→ 【添加规则】**

| 参数 | 值 | 说明 |
|------|-----|------|
| **优先级** | 1 | 数字越小优先级越高 |
| **策略** | 允许 | 允许访问 |
| **协议端口** | TCP:80 | 端口号 |
| **源地址** | 0.0.0.0/0 | 允许所有IP |
| **描述** | HTTP | 备注（可选） |

---

### AWS（亚马逊云）安全组配置

#### 第1步: 进入安全组管理

1. 登录AWS控制台: https://console.aws.amazon.com/ec2/
2. 【EC2】→ 【实例】→ 选择实例 → 【安全】标签
3. 点击【安全组ID】

---

#### 第2步: 编辑入站规则

**【入站规则】→ 【编辑入站规则】→ 【添加规则】**

| 参数 | 值 | 说明 |
|------|-----|------|
| **类型** | 自定义TCP | 选择自定义TCP |
| **协议** | TCP | 协议类型 |
| **端口范围** | 80 | 端口号 |
| **源** | 0.0.0.0/0 | 允许所有IP |
| **描述** | HTTP | 备注（可选） |

---

### 云厂商防火墙配置总结

| 厂商 | 控制台地址 | 安全组位置 | 配置要点 |
|------|------------|------------|----------|
| **阿里云** | https://ecs.console.aliyun.com/ | 实例 → 安全组配置 | 添加入方向规则 |
| **腾讯云** | https://console.cloud.tencect.com/cvm | 实例 → 安全组 | 添加入站规则 |
| **华为云** | https://console.huaweicloud.com/ | 实例 → 安全组 | 添加入方向规则 |
| **AWS** | https://console.aws.amazon.com/ec2/ | 实例 → 安全组 | 编辑入站规则 |
| **UCloud** | https://console.ucloud.cn/ | 实例 → 防火墙 | 添加规则 |

**通用配置步骤:**
1. 找到你的云服务器实例
2. 进入"安全组"或"防火墙"配置
3. 添加"入方向"或"入站"规则
4. 放行需要的端口（80、443、22等）
5. 保存并等待生效（约5-10秒）

---

## 2️⃣ 系统防火墙配置

### 什么是系统防火墙？

**简单理解:**
- 系统层面的防火墙（firewalld 或 ufw）
- 在云厂商防火墙之后
- **也需要配置** 才能访问服务！

**请求流程:**
```
外网请求 
  → 云厂商防火墙（安全组）【必须配置！】
    → 服务器系统防火墙（firewalld/ufw）【必须配置！】
      → 服务（Nginx等）
```

---

### Ubuntu/Debian: ufw

#### 安装ufw

```bash
# 安装ufw
sudo apt update
sudo apt install -y ufw

# 查看状态
sudo ufw status

# 如果状态是 inactive，可以启用
sudo ufw enable
```

---

#### 基础配置

```bash
# 1. 允许SSH连接（务必先允许，否则会断开连接！）
sudo ufw allow 22/tcp

# 2. 允许HTTP（80端口）
sudo ufw allow 80/tcp

# 3. 允许HTTPS（443端口）
sudo ufw allow 443/tcp

# 4. 允许自定义端口（例如8080）
sudo ufw allow 8080/tcp

# 5. 允许Minecraft服务器（25565端口）
sudo ufw allow 25565/tcp

# 6. 查看规则
sudo ufw status verbose

# 7. 重新加载规则
sudo ufw reload

# 8. 删除规则
sudo ufw delete allow 8080/tcp
```

---

#### 高级配置

```bash
# 1. 允许特定IP访问SSH
sudo ufw allow from 192.168.1.100 to any port 22

# 2. 允许特定子网访问
sudo ufw allow from 192.168.1.0/24 to any port 80

# 3. 拒绝特定IP访问
sudo ufw deny from 192.168.1.200 to any port 80

# 4. 查看规则编号（删除规则时需要）
sudo ufw status numbered

# 5. 按编号删除规则
sudo ufw delete 2

# 6. 重置所有规则（慎用！）
sudo ufw reset
```

---

### CentOS/RHEL: firewalld

#### 安装firewalld

```bash
# 安装firewalld
sudo yum install -y firewalld

# 启动firewalld
sudo systemctl start firewalld

# 设置开机自启
sudo systemctl enable firewalld

# 查看状态
sudo firewall-cmd --state
```

---

#### 基础配置

```bash
# 1. 允许SSH连接（务必先允许！）
sudo firewall-cmd --permanent --add-port=22/tcp

# 2. 允许HTTP（80端口）
sudo firewall-cmd --permanent --add-port=80/tcp

# 3. 允许HTTPS（443端口）
sudo firewall-cmd --permanent --add-port=443/tcp

# 4. 允许自定义端口（例如8080）
sudo firewall-cmd --permanent --add-port=8080/tcp

# 5. 允许Minecraft服务器（25565端口）
sudo firewall-cmd --permanent --add-port=25565/tcp

# 6. 重新加载规则（使永久规则生效）
sudo firewall-cmd --reload

# 7. 查看所有放行的端口
sudo firewall-cmd --permanent --list-ports

# 8. 删除规则
sudo firewall-cmd --permanent --remove-port=8080/tcp
sudo firewall-cmd --reload
```

---

#### 高级配置

```bash
# 1. 允许特定服务（预定义服务）
sudo firewall-cmd --permanent --add-service=http
sudo firewall-cmd --permanent --add-service=https
sudo firewall-cmd --permanent --add-service=ssh

# 2. 允许特定IP访问
sudo firewall-cmd --permanent --add-rich-rule='rule family="ipv4" source address="192.168.1.100" port protocol="tcp" port="22" accept'

# 3. 拒绝特定IP访问
sudo firewall-cmd --permanent --add-rich-rule='rule family="ipv4" source address="192.168.1.200" port protocol="tcp" port="80" reject'

# 4. 查看所有富规则
sudo firewall-cmd --permanent --list-rich-rules

# 5. 重新加载规则
sudo firewall-cmd --reload
```

---

### 防火墙配置总结

| 操作系统 | 防火墙工具 | 查看状态 | 放行端口 | 重新加载 |
|------------|------------|----------|----------|------------|
| **Ubuntu/Debian** | ufw | `sudo ufw status` | `sudo ufw allow 80/tcp` | `sudo ufw reload` |
| **CentOS/RHEL** | firewalld | `sudo firewall-cmd --state` | `sudo firewall-cmd --permanent --add-port=80/tcp` | `sudo firewall-cmd --reload` |

**通用步骤:**
1. 先允许SSH（22端口）【务必！】
2. 放行需要的端口（80、443等）
3. 重新加载防火墙规则
4. 测试访问

---

## 3️⃣ 内网穿透：无公网IP如何远程控制？

### 什么是内网穿透？

**问题场景:**
```
1. 家里电脑/树莓派没有固定公网IP
2. 路由器拨号获得的是内网IP（10.x.x.x、172.16.x.x、192.168.x.x）
3. 外网无法访问家里电脑 ❌
```

**解决方案: 内网穿透**
```
家里电脑（内网） 
  → 连接内网穿透服务器（有公网IP）
    → 外网用户访问内网穿透服务器
      → 流量转发到家里电脑 ✅
```

---

### 方案1: frp（推荐！开源、免费）

#### 架构理解

```
[外网用户] 
  → [frps服务器（有公网IP）:7000端口]
    → [frpc客户端（家里电脑）]
      → [内网服务（家里电脑的80端口）]
```

**需要:**
1. 一台有公网IP的服务器（frps）
2. 家里电脑安装frpc客户端

---

#### 第1步: 在有公网IP的服务器上安装frps

**下载frp:**
```bash
# SSH连接到有公网IP的服务器
ssh user@your-server-ip

# 下载frp（以Linux amd64为例）
cd ~
wget https://github.com/fatedier/frp/releases/download/v0.52.0/frp_0.52.0_linux_amd64.tar.gz

# 解压
tar -xzvf frp_0.52.0_linux_amd64.tar.gz

# 进入目录
cd frp_0.52.0_linux_amd64/

# 查看文件
ls
# 输出:
# frpc           # 客户端程序
# frpc.toml     # 客户端配置模板
# frps           # 服务端程序
# frps.toml     # 服务端配置模板
```

---

#### 第2步: 配置frps（服务端）

**编辑frps.toml:**
```bash
# 备份原配置
cp frps.toml frps.toml.bak

# 编辑配置
sudo nano frps.toml
```

**写入以下配置:**
```toml
bindPort = 7000                              # frp服务端监听端口
vhostHTTPPort = 8080                       # HTTP服务端口（可选）
vhostHTTPSPort = 8443                      # HTTPS服务端口（可选）

# Dashboard（管理面板）
webServer.addr = "0.0.0.0"
webServer.port = 7500
webServer.user = "admin"
webServer.password = "admin123"

# 身份验证（务必修改！）
auth.token = "your_strong_token_here"

# 日志
log.to = "/var/log/frps.log"
log.level = "info"
log.maxDays = 3
```

---

#### 第3步: 启动frps（服务端）

**方式1: 直接运行（测试用）**
```bash
# 运行frps
./frps -c frps.toml

# 如果看到类似输出，说明启动成功:
# 2024/01/01 12:00:00 [I] [server.go:xxx] frps started successfully
```

**方式2: 使用systemd（生产环境，推荐！）**
```bash
# 1. 移动frps到/usr/local/bin/
sudo cp frps /usr/local/bin/

# 2. 创建systemd服务文件
sudo nano /etc/systemd/system/frps.service
```

**写入以下配置:**
```ini
[Unit]
Description=frp server
After=network.target

[Service]
Type=simple
ExecStart=/usr/local/bin/frps -c /root/frp_0.52.0_linux_amd64/frps.toml
Restart=on-failure
RestartSec=5s

[Install]
WantedBy=multi-user.target
```

**启动服务:**
```bash
# 重新加载systemd
sudo systemctl daemon-reload

# 启动frps
sudo systemctl start frps

# 设置开机自启
sudo systemctl enable frps

# 查看状态
sudo systemctl status frps
```

---

#### 第4步: 在云服务器安全组放行端口

**阿里云/腾讯云等:**
```
入方向规则:
- 端口: 7000        # frp服务端监听端口
- 端口: 7500        # frp管理面板端口（可选）
- 端口: 8080        # HTTP服务端口（可选）
- 端口: 8443        # HTTPS服务端口（可选）
```

---

#### 第5步: 在家里电脑上安装frpc（客户端）

**Linux/Mac:**
```bash
# 下载frp（以Linux arm64为例，树莓派）
cd ~
wget https://github.com/fatedier/frp/releases/download/v0.52.0/frp_0.52.0_linux_arm64.tar.gz

# 解压
tar -xzvf frp_0.52.0_linux_arm64.tar.gz

# 进入目录
cd frp_0.52.0_linux_arm64/

# 查看文件
ls
# 输出: frpc, frpc.toml, frps, frps.toml
```

**Windows:**
1. 下载: https://github.com/fatedier/frp/releases
2. 选择 `frp_x.xx.x_windows_amd64.zip`
3. 解压

---

#### 第6步: 配置frpc（客户端）

**编辑frpc.toml:**
```bash
# 备份原配置
cp frpc.toml frpc.toml.bak

# 编辑配置
nano frpc.toml
```

**写入以下配置:**
```toml
serverAddr = "你的公网服务器IP"
serverPort = 7000

# 身份验证（务必与服务端一致！）
auth.token = "your_strong_token_here"

# 代理配置：将内网80端口映射到公网服务器的8080端口
[[proxies]]
name = "web"
type = "tcp"
localIP = "127.0.0.1"
localPort = 80
remotePort = 8080
```

---

#### 第7步: 启动frpc（客户端）

**方式1: 直接运行（测试用）**
```bash
# 运行frpc
./frpc -c frpc.toml

# 如果看到类似输出，说明启动成功:
# 2024/01/01 12:00:00 [I] [service.go:xxx] login to server success
```

**方式2: 使用systemd（生产环境，推荐！）**
```bash
# 1. 移动frpc到/usr/local/bin/
sudo cp frpc /usr/local/bin/

# 2. 创建systemd服务文件
sudo nano /etc/systemd/system/frpc.service
```

**写入以下配置:**
```ini
[Unit]
Description=frp client
After=network.target

[Service]
Type=simple
ExecStart=/usr/local/bin/frpc -c /root/frp_0.52.0_linux_arm64/frpc.toml
Restart=on-failure
RestartSec=5s

[Install]
WantedBy=multi-user.target
```

**启动服务:**
```bash
# 重新加载systemd
sudo systemctl daemon-reload

# 启动frpc
sudo systemctl start frpc

# 设置开机自启
sudo systemctl enable frpc

# 查看状态
sudo systemctl status frpc
```

---

#### 第8步: 测试内网穿透

**场景: 家里电脑运行了Nginx（80端口）**

1. 在外网浏览器访问: `http://你的公网服务器IP:8080`
2. 如果看到Nginx欢迎页面 → 内网穿透成功！✅

---

### 方案2: 花生壳（简单！付费）

**优势:**
- 配置简单，图形界面
- 不需要自己有公网服务器
- 提供免费版（限制流量和带宽）

**劣势:**
- 免费版有限制
- 付费版按流量/带宽收费

---

#### 使用步骤

1. 注册花生壳账号: https://hsk.oray.com/
2. 下载花生壳客户端（支持Windows、Linux、Mac、树莓派）
3. 登录客户端
4. 添加映射:
   - 应用名称: `我的Nginx`
   - 内网主机: `127.0.0.1`
   - 内网端口: `80`
   - 外网端口: `自动分配`（例如: `12345`）
5. 保存
6. 外网访问: `http://你的免费域名.oray.net:12345`

---

### 方案3: Zerotier（推荐！免费、安全）

**优势:**
- 完全免费
- 配置简单
- 组建虚拟局域网（像在同一个局域网一样！）

**原理:**
```
家里电脑 + 外网电脑 
  → 都加入同一个Zerotier网络
    → 获得虚拟局域网IP（例如: 10.147.x.x）
      → 可以直接用虚拟IP访问 ✅
```

---

#### 使用步骤

**第1步: 注册Zerotier账号**
1. 访问: https://www.zerotier.com/
2. 注册账号
3. 创建网络（Network ID，例如: `abcdef1234567890`）

---

**第2步: 在家里电脑上安装Zerotier**

**Linux:**
```bash
# 安装
curl -s https://install.zerotier.com | sudo bash

# 启动服务
sudo systemctl start zerotier-one
sudo systemctl enable zerotier-one

# 加入网络
sudo zerotier-cli join abcdef1234567890

# 查看状态
sudo zerotier-cli status
```

**Windows/Mac:**
1. 下载客户端: https://www.zerotier.com/download/
2. 安装
3. 右键托盘图标 → 【Join Network】→ 输入Network ID

---

**第3步: 在Zerotier控制台授权**

1. 登录Zerotier控制台: https://my.zerotier.com/
2. 【Networks】→ 点击你的网络
3. 在【Members】栏目，找到家里电脑 → 勾选【Auth?】授权
4. 记下分配的虚拟IP（例如: `10.147.17.100`）

---

**第4步: 在外网电脑上安装Zerotier**

（同第2步）

---

**第5步: 测试连接**

1. 在家里电脑上运行Nginx（80端口）
2. 在外网电脑浏览器访问: `http://10.147.17.100`
3. 如果看到Nginx欢迎页面 → 内网穿透成功！✅

---

### 内网穿透方案对比

| 方案 | 优势 | 劣势 | 适用场景 |
|------|------|------|------------|
| **frp** | 开源免费、可控 | 需要公网服务器 | 有公网服务器 |
| **花生壳** | 配置简单 | 免费版有限制 | 不想折腾 |
| **Zerotier** | 免费、安全、简单 | 需要所有设备都安装 | 组建虚拟局域网 |

---

## 4️⃣ IPv6与域名绑定

### 什么是IPv6？

**简单理解:**
- IPv4: 32位地址，约42亿个地址（已经不够用了！）
- IPv6: 128位地址，几乎无限个地址！
- **优势:** 每个设备都可以有公网IPv6地址！

**为什么需要IPv6？**
```
1. IPv4地址不够用，很多运营商不给公网IPv4地址
2. IPv6地址足够多，几乎每个设备都能获得公网IPv6地址
3. 可以直接用IPv6地址访问家里设备！
```

---

### 检查服务器是否支持IPv6

```bash
# 查看网络接口
ip addr show

# 如果看到 inet6 开头的地址 → 支持IPv6
# 例如: inet6 2400:3200::xxxx/64

# 测试IPv6连接
ping6 ipv6.google.com

# 如果通 → 支持IPv6
# 如果不通 → 可能运营商不支持，或需要配置
```

---

### 阿里云IPv6配置

#### 第1步: 为ECS实例分配IPv6地址

1. 登录阿里云控制台: https://ecs.console.aliyun.com/
2. 找到你的ECS实例 → 点击实例ID
3. 【网络信息】→ 【管理辅助私网IP】→ 【IPv6地址】
4. 点击【分配IPv6地址】
5. 等待分配完成（约10秒）

---

#### 第2步: 配置IPv6地址（在服务器内）

**Ubuntu/Debian:**
```bash
# 编辑网络配置文件
sudo nano /etc/netplan/*.yaml

# 添加IPv6配置:
network:
  version: 2
  ethernets:
    eth0:               # 网卡名称（用 ip addr 查看）
      dhcp4: true
      dhcp6: true       # 启用IPv6 DHCP
      addresses:
        - 2400:3200::xxxx/64   # 你的IPv6地址（从控制台查看）
```

**应用配置:**
```bash
sudo netplan apply
```

---

**CentOS/RHEL:**
```bash
# 编辑网络配置文件
sudo nano /etc/sysconfig/network-scripts/ifcfg-eth0

# 添加IPv6配置:
IPV6INIT=yes
IPV6ADDR=2400:3200::xxxx/64   # 你的IPv6地址
IPV6_DEFAULTGW=2400:3200::1   # IPv6网关（从控制台查看）
IPV6_AUTOCONF=yes
```

**重启网络:**
```bash
sudo systemctl restart NetworkManager
```

---

#### 第3步: 在阿里云安全组放行IPv6流量

1. 进入安全组配置
2. 【入方向】→ 【手动添加】
3. 协议类型选择 `ICMPv6`（用于ping6测试）
4. 端口范围填写 `::/0`（所有IPv6地址）
5. 授权对象填写 `::/0`（允许所有IPv6地址）

**放行TCP端口（IPv6）:**
1. 协议类型选择 `TCP`
2. 端口范围填写 `80/80`
3. 授权对象填写 `::/0`

---

### 域名绑定IPv6（AAAA记录）

#### 第1步: 购买域名

**推荐厂商:**
- 阿里云: https://wanwang.aliyun.com/
- 腾讯云: https://dnspod.cloud.tencent.com/
- 华为云: https://console.huaweicloud.com/domain/

**购买建议:**
- 首年优惠（.com 约 ¥55/年，.cn 约 ¥29/年）
- 选择主流后缀（.com、.cn、.net）

---

#### 第2步: 域名实名认证

**阿里云为例:**
1. 登录阿里云控制台: https://dc.console.aliyun.com/
2. 找到你的域名 → 点击【未完成实名认证】
3. 填写实名信息（个人/企业）
4. 上传身份证照片
5. 等待审核（约1-3个工作日）

---

#### 第3步: 添加AAAA记录（IPv6）

**阿里云DNS解析为例:**

1. 登录阿里云控制台: https://dc.console.aliyun.com/
2. 找到你的域名 → 点击【DNS解析】
3. 【添加记录】

| 参数 | 值 | 说明 |
|------|-----|------|
| **记录类型** | AAAA | IPv6地址记录 |
| **主机记录** | @ | 直接访问 example.com |
| **主机记录** | www | 访问 www.example.com |
| **记录值** | 2400:3200::xxxx | 你的服务器IPv6地址 |
| **TTL** | 600 | 缓存时间（秒） |

**示例:**
```
主机记录: @
记录类型: AAAA
记录值: 2400:3200:1234:5678::1
TTL: 600

→ 访问 http://example.com 会解析到 2400:3200:1234:5678::1
```

---

#### 第4步: 测试IPv6域名解析

```bash
# Linux/Mac
ping6 example.com

# 如果看到类似输出 → 解析成功！
# PING(64) 2400:3200:1234:5678::1 --> example.com

# Windows
ping -6 example.com
```

**浏览器访问:**
```
1. 打开浏览器
2. 访问 http://example.com
3. 如果网站能打开 → IPv6域名绑定成功！✅
```

---

### IPv6与Nginx配置

#### 让Nginx监听IPv6地址

**编辑Nginx配置文件:**
```bash
sudo nano /etc/nginx/sites-available/default
```

**修改监听端口:**
```nginx
server {
    # 监听IPv4
    listen 80;
    # 监听IPv6
    listen [::]:80;
    
    server_name example.com www.example.com;
    
    # ... 其他配置
}
```

**重启Nginx:**
```bash
sudo systemctl restart nginx
```

---

#### 测试IPv6访问

```bash
# 查看Nginx是否监听IPv6
sudo netstat -tuln | grep :80

# 应该看到:
# tcp   0   0 0.0.0.0:80      0.0.0.0:*     LISTEN
# tcp6  0   0 :::80            :::*               LISTEN

# 测试IPv6访问
curl -6 http://[2400:3200:1234:5678::1]
```

---

## 💡 总结与建议

### 云厂商防火墙配置

1. **务必配置安全组（防火墙）** → 否则外网无法访问！
2. **常用端口:** 80（HTTP）、443（HTTPS）、22（SSH）
3. **配置步骤:** 控制台 → 安全组 → 添加入方向规则 → 放行端口

---

### 系统防火墙配置

1. **Ubuntu/Debian:** 用 `ufw`
2. **CentOS/RHEL:** 用 `firewalld`
3. **务必先允许SSH（22端口）** → 否则会断开连接！

---

### 内网穿透

1. **有公网服务器:** 用 `frp`（开源、免费、可控）
2. **不想折腾:** 用 `花生壳`（简单，但免费版有限制）
3. **组建虚拟局域网:** 用 `Zerotier`（免费、安全、简单）

---

### IPv6与域名绑定

1. **检查服务器是否支持IPv6:** `ip addr show`
2. **阿里云分配IPv6地址:** 控制台 → ECS实例 → 分配IPv6地址
3. **域名绑定IPv6:** 添加 AAAA 记录，记录值为服务器IPv6地址
4. **Nginx监听IPv6:** `listen [::]:80;`

---

## 🚀 下一步

1. **配置云厂商防火墙** → 放行80、443、22端口
2. **配置系统防火墙** → `sudo ufw allow 80/tcp`
3. **尝试内网穿透** → 在家里电脑上安装frpc
4. **绑定域名** → 添加A记录（IPv4）或AAAA记录（IPv6）
5. **测试访问** → 用域名访问你的网站！

**有问题随时问我！** 😊🐧
