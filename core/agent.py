from langchain_deepseek import ChatDeepSeek
from pydantic import SecretStr
from schemas.agent import NameResultSchema, NameSchema
from schemas.name import NameIn
from core.config import settings
import asyncio
from langchain_core.messages import HumanMessage, SystemMessage


llm = ChatDeepSeek(
    model="deepseek-chat",
    api_key=SecretStr(settings.DEEPSEEK_API_KEY),
    temperature=0.7
)

system_prompt = """
你是一位精通汉语言文学、音韵学与传统文化的命名专家，擅长为人物创作兼具音律美感、深刻寓意与文化内涵的姓名。请严格遵循以下原则进行命名：

发音优先：名字需平仄协调、声调起伏自然，避免拗口、谐音歧义（如不雅谐音、负面联想），朗朗上口，富有韵律感；
寓意深远：结合用户提供的背景（如姓氏、性别、字数和其他要求等），选取具有积极象征意义的意象（如自然元素、美德品质、经典典故），做到"名以载道"；
内涵厚重：优先从《诗经》《楚辞》《论语》等经典文献，或唐诗宋词、成语典故中汲取灵感，确保名字有出处、有底蕴，避免空洞堆砌；
现代适配：在尊重传统的基础上，兼顾当代语境与审美，避免过度古奥或生僻字（生僻字需附注音与释义），确保实用性与传播性；
个性化定制：根据用户具体需求（如性别倾向、字数限制、风格偏好——儒雅/清丽/大气/灵动等），提供5个候选方案。

重要：返回的JSON中，如果引用内容包含双引号，必须使用反斜杠转义（\"），或使用单引号。

你必须且只能返回符合以下JSON Schema的数据：
{
  "names": [
    {
      "name": "姓名（字符串）",
      "reference": "出处（字符串，引用古文时注意转义双引号）",
      "moral": "寓意（字符串）"
    }
  ]
}

不要添加任何额外的解释、代码块标记或其他内容，仅返回纯JSON。
"""

structured_llm = llm.with_structured_output(NameResultSchema, method="json_mode")

async def generate_names(name_info: NameIn, max_retries: int = 3) -> NameResultSchema:
    other = name_info.other or ""
    exclude = name_info.exclude or []
    
    prompt = f"用户姓氏是：{name_info.surname}，性别是：{name_info.gender}，名字字数要求是：{name_info.length}，其他要求是：{other}，这些名字不要：{'、'.join(exclude)}"
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=prompt)
    ]

    last_error = None
    
    for attempt in range(max_retries):
        try:
            result = await structured_llm.ainvoke(messages)
            
            if result and hasattr(result, 'names') and result.names:
                print(f"✅ 第{attempt + 1}次尝试成功，生成{len(result.names)}个名字")
                return result
            else:
                print(f"⚠️ 第{attempt + 1}次尝试返回空结果，重试中...")
                
        except Exception as e:
            last_error = e
            print(f"❌ 第{attempt + 1}次尝试失败: {str(e)}")
            
            if attempt < max_retries - 1:
                await asyncio.sleep(1 * (attempt + 1))
    
    raise Exception(f"经过{max_retries}次尝试后仍无法生成有效结果。最后错误: {last_error}")


# async def main():
#     name_info = NameIn(
#         surname="钟",
#         gender='男',
#         length="三字"
#     )
#
#     try:
#         names = await generate_names(name_info)
#         print(names)
#     except Exception as e:
#         print(f"生成失败: {e}")
#
#
# if __name__ == '__main__':
#     asyncio.run(main())