from openai import OpenAI
import json
import time
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# dataset = {
    # "dataset_name": "中文创意辅导对话数据集",
    # "language": "zh",
    # "samples": []
# }
# 读取文件内容
with open("dialog_dataset.json", 'r', encoding='utf-8') as f:
    existing_data = json.load(f)

client = OpenAI(
    api_key=os.getenv("MOONSHOT_API_KEY"),
    base_url="https://api.moonshot.cn/v1",
)

def generate_samples(num_batches=100, samples_per_batch=1):
    for i in range(num_batches):
        # try:
            completion = client.chat.completions.create(
                model="moonshot-v1-8k",
                messages=[
                    {
                        "role": "system",
                        "content": "你是一个教育领域对话数据生成助手，需要生成符合校园场景的师生对话。"
                    },
                    {
                        "role": "user",
                        "content": f"""请生成{samples_per_batch}条规范的JSON格式师生对话，要求：
                        1. 包含字段：dialog_id(从{i*samples_per_batch+1}开始递增)、domain、student_goal、turns
                        2. 教师回应必须包含：需求澄清、资源建议、鼓励行动
                        3. 领域分布：科技20%/艺术20%/航空航天20%/体育10%/文化10%/国防20%
                        4.你必须严格输出如下JSON格式，不要包含任何额外文本或解释
                        示例结构：
                        {{
                            "samples": [
                                {{
                                    "dialog_id": 1,
                                    "domain": "科技",
                                    "student_goal": "制作飞机",
                                    "turns": [
                                        {{"speaker": "学生", "text": "..."}},
                                        {{"speaker": "老师", "text": "...", "strategy": "需求澄清"}}
                                    ]
                                }}
                            ]
                        }}"""
                    }
                ],
                temperature=0.7,
                response_format={"type": "json_object"}  # 要求返回JSON
            )
            
            response = completion.choices[0].message.content
            print(response)
            data = json.loads(response)
            
            # 数据校验
            valid_samples = [
                s for s in data.get('samples', [])
                if all(k in s for k in ['dialog_id', 'domain', 'turns'])
            ]
            existing_data['samples'].extend(valid_samples)
            
            print(f"已生成批次 {i+1}/{num_batches}，当前总数：{len(existing_data['samples'])}")
            time.sleep(30)  # 避免速率限制
            
        # except Exception as e:
            # print(f"批次 {i+1} 出错：{str(e)}")
            # with open("error_log.txt", "a") as f:
                # f.write(f"批次{i+1}错误：{response}\n")

generate_samples()




# 保存数据集
with open("dialog_dataset.json", "w", encoding="utf-8") as f:
    json.dump(existing_data, f, ensure_ascii=False, indent=2)

print(f"最终生成 {len(existing_data['samples'])} 条数据")
# usage = client.usage.retrieve()
# print(f"已用: {usage['used']}, 剩余: {usage['remaining']}")