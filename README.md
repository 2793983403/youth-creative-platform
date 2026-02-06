# 玩创工坊平台

一个面向青少年的创意教育平台，集成了AI绘图、虚拟助手、游戏互动等多种功能模块。

## 项目简介

玩创工坊是一个综合性的创意教育平台，旨在通过AI技术和互动游戏，激发青少年的创造力和学习兴趣。平台包含多个功能模块，提供从创意表达到学习辅导的全方位支持。

## 功能模块

### 1. AI绘图和表达模块 (`shengtu.py`)
- **语音输入**: 支持通过麦克风录制语音提示词
- **智能识别**: 使用百度语音识别API将语音转为文字
- **AI绘图**: 调用智谱AI的CogView-3模型生成图片
- **图像理解**: 使用百度图像识别API分析生成的图片内容
- **交互界面**: 基于Gradio的Web界面，操作简单直观

### 2. 拼图游戏模块 (`pintu.py`)
- **多难度选择**: 支持3x3、4x4、5x5三种难度
- **随机图片**: 从图片库中随机选择拼图素材
- **操作方式**: 支持键盘（方向键/WASD）和鼠标点击操作
- **Web启动**: 通过Remi框架提供网页启动界面

### 3. 虚拟小灵宠模块 (`xiaolingchong.py`)
- **语音对话**: 支持语音输入和语音输出
- **情感陪伴**: AI扮演陪伴角色，与用户交流互动
- **视频展示**: 展示小灵宠的自我介绍视频
- **聊天历史**: 保存对话上下文，提供连贯的交流体验
- **文心一言**: 使用百度文心一言3.5模型进行对话生成

### 4. 虚拟老师模块 (`virtul teacher.py`)
- **虚拟形象**: 使用Pygame实现的动画虚拟老师
- **语音交互**: 按S键开始录音，按E键结束并获得回答
- **创意指导**: AI老师循循善诱，分步骤指导学生完成创意项目
- **实时动画**: 说话时播放唇形同步动画
- **教育对话**: 基于文心一言的教学对话系统

### 5. 对话数据生成工具 (`dialog.py`)
- **数据集生成**: 使用Moonshot API批量生成师生对话数据
- **多领域覆盖**: 包括科技、艺术、航空航天、体育、文化、国防等领域
- **标准化格式**: 生成JSON格式的结构化对话数据
- **质量控制**: 包含需求澄清、资源建议、鼓励行动等教学策略

### 6. 平台前端界面
位于 `web-platform/` 目录：

- **入口页面** (`index.html`): 平台主页
- **用户注册** (`register.html`): 用户注册功能
- **用户登录** (`checkin.html`): 用户登录功能
- **用户协议** (`xieyi.html`): 注册成功后的用户提示
- **限时创意模块** (`huaban/`): 包含画布、倒计时等创意工具
  - `canvas.html`: 绘画创作界面
  - `text-editor.html`: 文本编辑界面
  - `jishi.html`: 计时器功能
  - `daojishi.js`: 倒计时逻辑
  - `alert.js`: 提示弹窗

## 技术栈

### 后端技术
- **Python 3.x**: 主要开发语言
- **Gradio**: Web界面框架
- **Pygame**: 游戏和图形界面开发
- **Remi**: Python Web GUI框架

### AI服务
- **百度AI开放平台**:
  - 语音识别（ASR）
  - 语音合成（TTS）
  - 图像理解
- **智谱AI**: CogView-3图像生成
- **文心一言**: ERNIE 3.5对话生成
- **Moonshot AI**: 对话数据生成

### 音视频处理
- **PyAudio**: 音频录制
- **pydub**: 音频格式转换
- **OpenCV**: 视频处理

### 前端技术
- **HTML5/CSS3**: 页面结构和样式
- **JavaScript**: 交互逻辑

## 安装部署

### 环境要求
- Python 3.8+
- pip包管理器
- 操作系统: Windows/Linux/MacOS

### 安装步骤

1. **克隆项目**
```bash
git clone <repository-url>
cd youth-creative-platform
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

主要依赖包：
```
gradio
pygame
zhipuai
erniebot
baidu-aip
pydub
pyaudio
opencv-python
remi
python-dotenv
openai
```

3. **配置环境变量**

复制 `.env.example` 为 `.env` 并填入你的API密钥：

```bash
cp .env.example .env
```

编辑 `.env` 文件，填入以下信息：

```env
# 百度AI开放平台配置
BAIDU_APP_ID_SHENGTU=你的百度APP_ID
BAIDU_API_KEY_SHENGTU=你的百度API_KEY
BAIDU_SECRET_KEY_SHENGTU=你的百度SECRET_KEY

BAIDU_APP_ID_LINGCHONG=你的百度APP_ID
BAIDU_API_KEY_LINGCHONG=你的百度API_KEY
BAIDU_SECRET_KEY_LINGCHONG=你的百度SECRET_KEY

# 智谱AI配置
ZHIPU_API_KEY=你的智谱AI密钥

# 文心一言配置
ERNIE_ACCESS_TOKEN=你的文心一言Token

# Moonshot API配置
MOONSHOT_API_KEY=你的Moonshot密钥
```

4. **准备资源文件**

创建以下目录并放置相应资源：
```
mkdir -p audio images/tu images/say videos
```

- `audio/`: 存放音频文件
- `images/tu/`: 存放拼图游戏的图片素材
- `images/say/`: 存放虚拟老师说话动画帧（frame_0.png ~ frame_119.png）
- `images/man.png`: 虚拟老师静态图片
- `videos/`: 存放小灵宠介绍视频

## 使用说明

### 运行AI绘图模块
```bash
python shengtu.py
```
访问Gradio提供的URL，点击录音按钮，说出你的提示词，系统会自动生成图片并进行分析。

### 运行拼图游戏
```bash
python pintu.py
```
在浏览器中打开显示的URL，点击"开始拼图吧"按钮，按1/2/3键选择难度。

### 运行虚拟小灵宠
```bash
python xiaolingchong.py
```
访问Gradio界面，可以通过语音或文字与小灵宠对话。

### 运行虚拟老师
```bash
python "virtul teacher.py"
```
点击启动按钮后，按S键开始录音提问，按E键结束录音并获得回答。

### 生成对话数据集
```bash
python dialog.py
```
会自动批量生成师生对话数据并保存到 `dialog_dataset.json`。

### 启动Web平台
直接在浏览器中打开 `web-platform/index.html`。

## API密钥获取

### 百度AI开放平台
1. 访问 https://console.bce.baidu.com/ai/
2. 创建应用获取 APP_ID、API_KEY、SECRET_KEY

### 智谱AI
1. 访问 https://open.bigmodel.cn/
2. 注册并创建API密钥

### 文心一言
1. 访问 https://aistudio.baidu.com/
2. 获取 access_token

### Moonshot AI
1. 访问 https://platform.moonshot.cn/
2. 创建API密钥

## 项目结构

```
youth-creative-platform/
├── shengtu.py                    # AI绘图模块
├── pintu.py                      # 拼图游戏模块
├── xiaolingchong.py             # 虚拟小灵宠模块
├── xiaolingchong(1).py          # 小灵宠备用版本
├── virtul teacher.py            # 虚拟老师模块
├── dialog.py                    # 对话数据生成工具
├── dialog_dataset.json          # 对话数据集
├── chatbot_lora.ipynb          # LoRA微调笔记本
├── chatbot_xiaolingchong.ipynb # 小灵宠训练笔记本
├── .env                         # 环境变量配置（需自行创建）
├── .env.example                 # 环境变量模板
├── .gitignore                   # Git忽略文件
├── LICENSE                      # MIT开源许可证
├── README.md                    # 项目说明文档
├── requirements.txt             # Python依赖列表
└── web-platform/                # 平台前端界面
    ├── index.html               # 平台首页
    ├── register.html            # 注册页面
    ├── checkin.html             # 登录页面
    ├── xieyi.html              # 用户协议
    ├── favicon.ico             # 网站图标
    ├── css/                    # 样式文件夹
    ├── images/                 # 图片资源
    └── huaban/                 # 限时创意模块
        ├── index.html          # 画板入口
        ├── canvas.html         # 绘画界面
        ├── text-editor.html    # 文本编辑
        ├── jishi.html          # 计时器
        ├── daojishi.js         # 倒计时逻辑
        ├── alert.js            # 弹窗提示
        └── images/             # 模块图片
```

## 注意事项

1. **API配额**: 各API服务都有调用次数限制，请注意配额管理
2. **音频格式**: 百度语音识别要求16kHz采样率的WAV格式
3. **资源路径**: 首次运行前请确保所有资源文件路径正确
4. **网络连接**: 所有AI功能都需要网络连接
5. **隐私保护**: .env文件包含敏感信息，请勿上传到公开仓库

## 开发规范

### 代码提交前检查
- [ ] 确保 .env 文件未被提交
- [ ] 检查代码中是否有硬编码的敏感信息
- [ ] 更新 requirements.txt
- [ ] 测试所有功能模块

### 环境变量管理
- 所有API密钥必须存储在 `.env` 文件中
- 使用 `python-dotenv` 加载环境变量
- 提供 `.env.example` 作为配置模板

## 常见问题

### Q: 语音识别失败怎么办？
A: 检查麦克风权限，确保音频格式为16kHz WAV。

### Q: 图片生成失败？
A: 检查智谱AI的API密钥是否有效，配额是否充足。

### Q: 拼图游戏找不到图片？
A: 确保 `PICTURE_ROOT_DIR` 路径下有图片文件。

### Q: 虚拟老师动画不显示？
A: 检查 `images/say/` 目录下是否有完整的120帧动画图片。

## 贡献指南

欢迎提交Issue和Pull Request！

1. Fork本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交Pull Request

## 许可证

本项目采用 MIT 许可证。详见 LICENSE 文件。

## 联系方式

如有问题或建议，欢迎通过以下方式联系：

- 提交 GitHub Issue
- 发送邮件至项目维护者

## 更新日志

### v1.0.0 (2025-02-06)
- 初始版本发布
- 实现AI绘图、拼图游戏、虚拟小灵宠、虚拟老师等核心功能
- 添加环境变量管理
- 完善文档和部署说明

---

**玩创工坊** - 让创意点亮未来 ✨
