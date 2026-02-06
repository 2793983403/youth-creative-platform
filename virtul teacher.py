import pygame
import numpy as np
import time
from PIL import Image
import cv2
import os
import pyttsx3
import threading
from pyaudio import PyAudio, paInt16
import wave
import threading
from aip import AipSpeech
import erniebot
import tempfile
import remi.gui as gui
from remi import start, App
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

stop_recording_event = threading.Event()
# 录音完成标志
recording_complete = threading.Event()
#录音参数
framerate = 16000 # 采样率
num_samples = 2000 # 采样点
channels = 1 # 声道
sampwidth = 2 # 采样宽度2bytes
APP_ID = os.getenv("BAIDU_APP_ID_LINGCHONG")
API_KEY = os.getenv("BAIDU_API_KEY_LINGCHONG")
SECRET_KEY = os.getenv("BAIDU_SECRET_KEY_LINGCHONG")
client = AipSpeech(APP_ID, API_KEY, SECRET_KEY)
FILEPATH = os.getenv("MY_VOICES_PATH", r'D:\work_zxt\code\myvoices')
filepath = os.getenv("MY_SPEAK_PATH", r'D:\work_zxt\code\myspeak')
path = ''
#存储聊天历史
history = []

def teacher():
    # 常量 屏幕大小
    WIDTH, HEIGHT =450, 700
    print(cv2.__version__)
    # 初始化操作
    pygame.init()
    pygame.mixer.init()

    # 创建窗口
    screen = pygame.display.set_mode((WIDTH, HEIGHT))

    # 设置窗口标题
    pygame.display.set_caption('虚拟老师')

    # 添加系统时钟
    FPS = 30
    clock = pygame.time.Clock()
    # 创建用户自定义事件，每隔1000毫秒触发一次事件
    USER_EVENT = pygame.USEREVENT
    pygame.time.set_timer(USER_EVENT, 1000)
                                                   
      #保存文件
    def save_wave_file(filepath, data):
        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav', mode='wb',dir=filepath) as temp_file:
            wf = wave.open(temp_file.name, 'wb')
            global path
            path=temp_file.name
            print(path)
            wf.setnchannels(channels)
            wf.setsampwidth(sampwidth)
            wf.setframerate(framerate)
            wf.writeframes(b''.join(data))
            wf.close()




    # 虚拟人主角
    class VirtualMan(pygame.sprite.Sprite):
        def __init__(self, speed):
            super().__init__()
            man_image_path = os.getenv("MAN_IMAGE_PATH", 'D:/work_zxt/code/man.png')
            self.image = pygame.image.load(man_image_path)
            self.image_index = 0
            self.readt_to_change = 0
            self.rect = self.image.get_rect()
            # 缩放图片以适应屏幕大小
            self.image = pygame.transform.scale(self.image, (WIDTH, HEIGHT))
            self.rect.x, self.rect.y = 0, 100
            self.speed = speed
            self.frames = None
            self.current_frame = 0
            self.state = "idle"
            self.start = None

        def update(self, *args):
            if self.state == "say":
                if self.voice_playing and pygame.mixer.music.get_busy():
                
                    # 语音正在播放，更新动画帧
                    self.current_frame = (self.current_frame + 1) % len(self.frames)
                    self.image = pygame.transform.scale(self.frames[self.current_frame], (self.rect.width, self.rect.height))
                    screen.blit(self.image, self.rect)                                                                        
                else :
                    self.state = "idle"
                    self.voice_playing = False
                    self.current_frame = 0
                    self.frames.clear()
                    # self.state = "idle"
                    print("idle")
                    self.end = time.time()
                    print("time:" + str(self.end - self.start))
                    man_image_path = os.getenv("MAN_IMAGE_PATH", 'D:/work_zxt/code/man.png')
                    img = pygame.image.load(man_image_path)
                    self.image = pygame.transform.scale(img, (self.rect.width, self.rect.height))
                    print("语音播放完毕，动画停止")

        #说话动作
        def say(self):
            frames = []
            say_frames_path = os.getenv("SAY_FRAMES_PATH", "D:/work_zxt/say")
            for i in range(0, 120):
                img = pygame.image.load(f"{say_frames_path}/frame_{i}.png")
                # 调整图片尺寸
                img = pygame.transform.scale(img, (WIDTH, HEIGHT))
                frames.append(img)
            self.frames = frames
            print("frames count:" + str(len(self.frames)))
            self.current_frame = 0
            self.image = self.frames[self.current_frame]
            self.rect = self.image.get_rect()  # 更新self.rect的大小
            self.state = "say"
            self.start = time.time()
        
        
        
        def record_audio(self):
            global stop_recording_event
            
            pa = PyAudio()
            stream = pa.open(format=paInt16, channels=channels,
                    rate=framerate, input=True, frames_per_buffer=num_samples)
            print("开始录音...")
            frames = []
            while not stop_recording_event.is_set():
                data = stream.read(num_samples)
                frames.append(data)
            save_wave_file(FILEPATH, frames)
            stream.close()
            recording_complete.set()  # 标记录音完成
            print("录音结束.")
                # 读取录音文件
        def listen(self): 
            # global path 
            print(path)     
            with open(path, 'rb') as fp:
                voices = fp.read()
            try:
                # 参数dev\_pid：1536普通话(支持简单的英文识别)、1537普通话(纯中文识别)、1737英语、16
                result = client.asr(voices, 'wav', 16000, {'dev_pid': 1537, })
                
                result_text = result["result"][0]
                print("you said: " + result_text)
                return result_text
            except KeyError:
                print("KeyError")

        def Erniebot(self):
                erniebot.api_type = 'aistudio'
                erniebot.access_token = os.getenv("ERNIE_ACCESS_TOKEN")
                response = erniebot.ChatCompletion.create(
                    model='ernie-3.5',
                    messages=history,
                    system="你是一个指导老师，你要循循诱导青少年思考并帮助他们完成他们想做的创意,尽量每次的回答不要超过60个字，比如实施的步骤有很多步，你可以每次说一小步，问一下用户有没有理解和准备好，再说下一步",
                )
                print("Erniebot said:"+response.get_result())
                return response.get_result() 
        
        def play_voice(self,text):
            # 这里应该是播放语音的代码
            # print("1")
            self.voice_playing = True
            # print("2")
            result  = client.synthesis(text, 'zh', 1, {
                    'vol': 5,'per':0,'aue':6})
            if not isinstance(result, dict):
                with tempfile.NamedTemporaryFile(delete=False, suffix='.wav', mode='wb',dir=filepath) as temp_audio_file:
                            temp_audio_file.write(result)
                            temp_audio_file.seek(0)     
                            print(temp_audio_file.name)
            pygame.mixer.music.load(temp_audio_file.name)
            print("开始播放")
            pygame.mixer.music.play()

    # 初始化精灵组
    #bg_sprite = pygame.sprite.Group()
    man_sprite = pygame.sprite.Group()

    # 定义人物
    man = VirtualMan(4)
    man_sprite.add(man)

    # stop_recording_event = threading.Event()
    # 录音完成标志
    # recording_complete = threading.Event()


    # 保持运行状态
    
    while True:
            screen.fill((0, 0, 0))  # 将这行移到循环开始
            # ===========游戏帧的刷新===========
            clock.tick(FPS)
            pygame.key.stop_text_input()
            # print("Runtime:", pygame.time.get_ticks(), "ms")
            # 检测事件
            for event in pygame.event.get():
                # 检测关闭按钮被点击的事件
                if event.type == pygame.QUIT:
                    # 退出
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_s:
                        
                        stop_recording_event.clear() 
                        print("开始录音")
                        recording = True
                        record_thread = threading.Thread(target=man.record_audio)
                        record_thread.start()
                        # man.record_audio()
                    elif event.key == pygame.K_e:
                        print("停止录音")
                        if recording:
                            stop_recording_event.set()
                            recording = False 
                        recording_complete.wait()
            
                        result_text =man.listen() 
                        recording_complete.clear()
                        history.append({"role": "user", "content":result_text })
                        response=man.Erniebot()    
                        history.append({"role": "assistant", "content": response})
                        man.play_voice(response)  
                        man.say()
            
            for group in [man_sprite]:
                group.update()
                group.draw(screen)
        
            pygame.display.flip()

class MyApp(App):
        
        def main(self):
            # 创建一个窗口
            window = gui.VBox(width=300, height=200)
        
            # 创建一个文本标签
            label = gui.Label('Hello!,按下s键为开始录音，按下E键为结束录音', width=200, height=30)
            window.append(label)
        
            # 创建一个按钮
            button = gui.Button('Start Virtual Teacher!', width=200, height=30)
            window.append(button)
        
            # 定义按钮的点击事件处理函数
            def on_button_pressed(widget):
                threading.Thread(target=teacher()).start()
        
            # 绑定按钮的点击事件处理函数
            button.onclick.connect(on_button_pressed)
        
            # 返回窗口作为应用程序的主界面
            return window

    # 启动应用程序
start(MyApp,address='0.0.0.0', port=8080)













































































