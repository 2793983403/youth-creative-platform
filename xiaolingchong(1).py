import gradio as gr
from aip import AipSpeech
import erniebot 
import wave
from pydub import AudioSegment
from pydub.playback import play
import pygame
import tempfile
import sounddevice as sd
from IPython.display import Audio
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
pygame.init()
history=[]

APP_ID = '67190749'
API_KEY = 'YSPU1EOWET7IWFy5pk42MKy0'
SECRET_KEY = '9WGU7CkHuo7RCnuZa2y9BPwrWlQmddRE'
client = AipSpeech(APP_ID, API_KEY, SECRET_KEY)
FILEPATH = r'D:\work_zxt\code\myvoices.wav'
path='D:\\work_zxt\\code\\tts'

def save_wave_file(filepath):
    
    target_sample_rate = 16000  # 百度语音识别服务的标准采样率
    # 打开音频文件
    audio = AudioSegment.from_mp3(filepath)
    # 转换采样率
    audio = audio.set_frame_rate(target_sample_rate)
    # 保存转换后的音频文件
    audio.export(FILEPATH, format="wav")

 # 将语音转文本——STT
def listen():
  # 读取录音文件 
  with open(FILEPATH, 'rb') as fp:
    voices = fp.read()
  try:
    
    result = client.asr(voices, 'wav', 16000, {'dev_pid': 1537, })
    result_text = result["result"][0]
    print("you said: " + result_text)
    return result_text
  except KeyError:
    print("KeyError")

def Erniebot(text):
   

    # 加载本地保存的模型和分词器
    model_path = "D:\work_zxt\code\HuggingFace Transformers\save_model"
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForCausalLM.from_pretrained(model_path)
    
    # 创建推理管道
    pipe = pipeline("text-generation", model=model, tokenizer=tokenizer, device=-1)
    
    # 构造输入文本
    ipt = "Human: {}\n{}".format("text", "").strip() + "\n\nAssistant: "
    
    # 进行推理
    response=pipe(ipt, max_length=256, do_sample=True)
    if response:
        generated_text = response[0]['generated_text']
        start_index = generated_text.find("Assistant: ") + len("Assistant: ")
        assistant_text = generated_text[start_index:].strip()
    return assistant_text  
   
def tts(text):
        result  = client.synthesis(text, 'zh', 1, {
            'vol': 5,'per':103,'aue':6})
        
        if not isinstance(result, dict):
            with tempfile.NamedTemporaryFile(delete=False, suffix='.wav', mode='wb',dir=path) as temp_audio_file:
              temp_audio_file.write(result)
              temp_audio_file.seek(0)     
              print(temp_audio_file.name)
            pygame.mixer.music.load(temp_audio_file.name)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
              pygame.time.Clock().tick(10)
            pygame.mixer.music.stop()

# 录音文件转文本的过程
def process_audio(audio, chat_history=[]):
    if audio:
        save_wave_file(audio)
        text = listen()  
        if text is None:
            text="你好"
        responses, clear, updated_history= predict(text, chat_history)
                                
        return responses,None, updated_history   
    else:       
        # print(f"------{history}")
         inputs = chat_history[::2]
         outputs = chat_history[1::2]
         responses = []
         for i, o in zip(inputs, outputs):
           responses.append((i, o)) 
         return responses,None, chat_history 


def predict(input, chat_history=[]):    
    global history
    history.append({"role": "user", "content": input})
    chat_history.append(input)       
    response = Erniebot(input)
    history.append({"role": "assistant", "content": response})
    chat_history.append(response)  
    tts(response) 
    inputs = chat_history[::2]
    outputs = chat_history[1::2]
    responses = []
    for i, o in zip(inputs, outputs):
      responses.append((i, o))

    print("==取出输入：",inputs)
    print("==取出输出：",outputs)
    print("组合元组：",responses)
    print(chat_history)
    return responses, "", chat_history   
  
def clear_history():
    # 返回一个空列表来清空聊天记录
    return [], []    
with gr.Blocks() as demo:
    # 布局：视频播放器和音频录制组件在同一行
    with gr.Row():
        with gr.Column(scale=2):
             video_player = gr.Video(
                value="C:\\Users\\lenovo\\Videos\\xiaolingchong(1).mp4",
                format="mp4",
                 label="小灵宠自我介绍",
     
              )
        with gr.Column(scale=1):
            audio_recorder = gr.Audio(sources="microphone", type="filepath", label="录音")
    # 创建聊天机器人组件
    with gr.Row():
        chatbot = gr.Chatbot(elem_id="chatbot")
        state = gr.State([])
# 创建输入文本框
    with gr.Row():
        txt = gr.Textbox(show_label=False, placeholder="Enter text and press enter")
# 创建清空聊天记录按钮
    with gr.Row():
        clear_button = gr.Button("清空聊天记录")
    
    # 重要逻辑
    txt.submit(predict, [txt, state], [chatbot, txt, state])
    audio_recorder.change(process_audio, [audio_recorder, state], [chatbot, audio_recorder, state])
    clear_button.click(clear_history, [], [chatbot, state])

# CSS样式设置
demo.css = """
 #video_player video,#audio_recorder audio {
    width: 100%;  /* 设置视频播放器的宽度为100% */
    height: 300px; /* 高度自适应 */
}
"""

demo.launch(share=True)































  
