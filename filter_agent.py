import json
import re

class FilterAgent:
    def __init__(self, llm_client, query_topic):
        self.llm = llm_client
        self.query_topic = query_topic

    def evaluate_paper(self, paper):
        """对单篇论文进行长链评估 (包含提取文本和逻辑推理)"""
        system_prompt = """你是一个资深的人工智能研究助理。你的任务是评估一篇学术论文的相关性和创新性。
        请严格按照 JSON 格式返回响应，不要增加额外的解释或 Markdown 语法。
        """
        
        user_prompt = f"""
        我当前的研究方向是: {self.query_topic}
        
        请评估以下论文:
        标题: {paper.title}
        摘要: {paper.summary}
        
        请按照以下步骤思考:
        1. **相关性评分**: 这篇论文对我当前的研究方向有多大价值？(1-10分)
        2. **方法总结**: 用1-2句话总结该文提出的核心方法。
        3. **关键创新点**: 该文的主要创新点在哪里？(本段论文的对比思考)
        4. **基线/实验**: 该文在什么数据集上做实验？效果提升最显著的一个实验是什么？
        
        请输出以下 JSON 格式:
        {{"score": <int>, "method_summary": "<str>", "innovation": "<str>", "experiment_highlight": "<str>"}}
        """
        
        response = self.llm.generate(system_prompt, user_prompt)
        
        # 尝试解析 JSON
        try:
            # 移除 Markdown 代码块包裹
            cleaned = response.replace("```json", "").replace("```", "").strip()
            data = json.loads(cleaned)
            return data
        except Exception as e:
            # 如果解析失败，返回默认值
            return {"score": 0, "method_summary": "解析失败", "innovation": "解析失败", "experiment_highlight": "解析失败"}

    def deep_analysis(self, paper):
        """对最高分的论文进行深度长文分析(几乎全在消耗 Token)"""
        system_prompt = "你是顶会论文的审稿人。请用中文提供详细的深度阅读笔记和批判性思考。"
        
        user_prompt = f"""
        请对这篇论文进行深度阅读笔记（重点分析）:
        标题: {paper.title}
        摘要: {paper.summary}
        
        要求:
        1. 核心问题：该论文试图解决的具体挑战是什么？
        2. 方法与理论：他们的方法有哪些独特之处？与现有基线方法比有什么改进？
        3. 优缺点分析：给出该论文的至少一个强项和至少一个潜在的弱点。
        4. 个人启发：如果我要跟进这个方向，我接下来可以做什么？
        
        格式要求：请用 Markdown 排版，标题要清晰。字数在 400-500 字左右。
        """
        return self.llm.generate(system_prompt, user_prompt)