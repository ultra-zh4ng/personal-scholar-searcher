import openai
import requests

class LLMClient:
    def __init__(self, config):
        self.config = config
        if config.USE_OLLAMA:
            self.model = config.OLLAMA_MODEL
            self.url = config.OLLAMA_BASE_URL
        else:
            self.client = openai.OpenAI(api_key=config.OPENAI_API_KEY)
            self.model = config.OPENAI_MODEL

    def generate(self, system_prompt, user_prompt):
        """生成文本的核心方法 (不依赖 LangChain，轻量高效)"""
        if self.config.USE_OLLAMA:
            # 调用 Ollama
            payload = {
                "model": self.model,
                "system": system_prompt,
                "prompt": user_prompt,
                "stream": False,
                "options": {"num_predict": 1024} #控制生成长度
            }
            resp = requests.post(self.url, json=payload)
            if resp.status_code == 200:
                return resp.json().get("response", "")
            else:
                return f"Error: {resp.text}"
        else:
            # 调用 OpenAI
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ]
            )
            return completion.choices[0].message.content