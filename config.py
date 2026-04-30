import os

# ============= 搜索配置 =============
# 搜索查询关键词 (arXiv 语法，例如: 'cat:cs.AI AND ti:"large language model"' )
DEFAULT_QUERY = 'cat:cs.LG AND reinforcement learning' 

# 每轮抓取的最大论文数量
MAX_PAPERS = 15

# ============= LLM 配置 (二选一) =============
# 1. 使用 OpenAI (需要 API Key，容易消耗 Token，适合申请时展示)
# 如果在申请时，建议使用 OpenAI 来展示“真实的 Token 消耗”
OPENAI_API_KEY = "sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" # 填你的 Key
OPENAI_MODEL = "gpt-4o"  # 或者 gpt-3.5-turbo

# 2. 使用 Ollama (本地免费运行，适合本地测试验证)
# 如果你没有 API Key，安装 Ollama 后可以直接用这个
OLLAMA_MODEL = "llama3"  # 例如: llama3, mistral, qwen2.5
OLLAMA_BASE_URL = "http://localhost:11434/api/generate"

# 是否使用本地 Ollama？ True 或 False
USE_OLLAMA = False 

# ============= 保存路径 =============
DOWNLOADS_DIR = "./papers_download"
REPORT_FILE = "./daily_report.md"