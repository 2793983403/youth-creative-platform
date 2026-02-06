import requests
import json
from aip import AipSpeech
from zhipuai import ZhipuAI
import gradio as gr
from pydub import AudioSegment
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 百度API密钥
API_KEY = os.getenv("BAIDU_API_KEY_SHENGTU")
SECRET_KEY = os.getenv("BAIDU_SECRET_KEY_SHENGTU")
APP_ID = os.getenv("BAIDU_APP_ID_SHENGTU")
FILEPATH = os.getenv("AUDIO_FILE_PATH", r'D:\work_zxt\code\hisvoices.wav')
URL = None
client = AipSpeech(APP_ID, API_KEY, SECRET_KEY)


def get_access_token():
    """
    使用 AK，SK 生成鉴权签名（Access Token）
    :return: access_token，或是None(如果错误)
    """
    url = "https://aip.baidubce.com/oauth/2.0/token"
    params = {"grant_type": "client_credentials", "client_id": API_KEY, "client_secret": SECRET_KEY}
    return str(requests.post(url, params=params).json().get("access_token"))


# 图像识别获取id
def image_identification(image_url):
    access_token = get_access_token()
    url = f"https://aip.baidubce.com/rest/2.0/image-classify/v1/image-understanding/request?access_token={access_token}"

    payload = json.dumps({
        "output_CHN": True,
        "url": image_url,
        'question'  : "描述图片主体，主题，情感和背景。"
    })

    headers = {
        'Content-Type': 'application/json'
    }

    response = requests.post(url, headers=headers, data=payload).json()

    # 打印响应内容以进行调试
    print("Image Identification Response:", response)

    if 'result' in response:
        return response['result']['task_id']
    else:
        raise ValueError("Image identification failed: no result found in response")


def get_image_identification(id):
    access_token = get_access_token()
    url = f"https://aip.baidubce.com/rest/2.0/image-classify/v1/image-understanding/get-result?access_token={access_token}"

    payload = json.dumps({"task_id": id})
    headers = {
        'Content-Type': 'application/json'
    }

    response = requests.post(url, headers=headers, data=payload).json()
    print("Get Image Response:", response)
    while response['result']['ret_code'] != 0 :
      response = requests.post(url, headers=headers, data=payload).json()
    print("Get Image Response:", response)
    # 打印响应内容以进行调试
    print("Get Image Response:", response)

    if 'result' in response:

        description = response['result'].get('description')
        return description
    else:
        raise ValueError("Get image failed: no result found in response")


def recognize_speech(filename):
    """识别语音"""
    with open(filename, 'rb') as fp:
        response = client.asr(fp.read(), 'wav', 16000, {'dev_pid': 1537})
        if 'result' in response:
            return response['result'][0]
        else:
            return None


def generate_image(prompt):
    """
    根据提示词生成图片
    :param prompt: 用户输入的提示词
    :return: 图片URL
    """
    clientZhipu = ZhipuAI(api_key=os.getenv("ZHIPU_API_KEY"))
    response = clientZhipu.images.generations(
        model="cogview-3",  # 填写需要调用的模型名称
        prompt=prompt,
    )
    if response and response.data:
        return response.data[0].url
    else:
        return None


def save_wave_file(filepath):
    target_sample_rate = 16000  # 百度语音识别服务的标准采样率
    # 打开音频文件
    audio = AudioSegment.from_mp3(filepath)
    # 转换采样率
    audio = audio.set_frame_rate(target_sample_rate)
    # 保存转换后的音频文件
    audio.export(FILEPATH, format="wav")


def process_audio(file_path):
    global URL
    # 识别语音
    if file_path is None:
        return "点击录制", None, None
    save_wave_file(file_path)
    prompt = recognize_speech(FILEPATH)
    if not prompt:
        return "语音识别失败", None, None

    # 生成图片
    image_url = generate_image(prompt)
    URL=image_url
    if not image_url:
        return "图片生成失败", None, None
    return prompt,image_url

    # 识别图片
def update_output() :   
    try:
        Id = image_identification(URL)
        text = get_image_identification(Id)
    except Exception as e:
        return str(e)

    return text

def clear_history():
    # 返回一个空列表来清空聊天记录
    return None,None    
def process_input(user_input):
    return user_input 
# 创建Gradio界面
with gr.Blocks() as demo:
    # fn=process_audio,
    audio_recorder=gr.Audio(sources="microphone", type="filepath", label="录音你的提示词")
    
    # inputs.change(process_audio, [inputs], [chatbot, audio_recorder, state])
    with gr.Row():
       input=gr.Textbox(label="识别到的提示词")
    with gr.Row():   
       image=gr.Image(label="生成的图片")
    with gr.Row(): 
        myinput=gr.Textbox(label="来描述一下图片内容吧")
    with gr.Row():
       output=gr.Textbox(label="ai识别的图像内容")
    with gr.Row():
        update_button = gr.Button("AI输出")
    with gr.Row():
     clear_button = gr.Button("清空输入和输出")    
    stored_url = gr.State("") 
    audio_recorder.change(process_audio,inputs=[audio_recorder], outputs=[input,image])
    update_button.click(update_output, inputs=[], outputs=[output])
    myinput.submit(process_input, [myinput], [myinput])
    clear_button.click(clear_history, [], [myinput, output])
    demo.title="语音提示词生成图片"
    demo.description="通过语音输入提示词并生成对应的图片。"


if __name__ == '__main__':
  demo.launch(share=True)
