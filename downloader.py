import os
import requests

def download_pdf(paper, download_dir):
    """下载论文的 PDF 并保存到本地"""
    if not os.path.exists(download_dir):
        os.makedirs(download_dir)
    
    # 构造安全的文件名
    safe_title = "".join(c for c in paper.title if c.isalnum() or c in (' ', '-', '_')).rstrip()
    filename = f"{safe_title[:50]}.pdf"
    filepath = os.path.join(download_dir, filename)
    
    # 如果文件已存在，跳过
    if os.path.exists(filepath):
        return filepath
        
    try:
        # 尝试下载 PDF
        if paper.pdf_url:
            response = requests.get(paper.pdf_url, stream=True)
            if response.status_code == 200:
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                return filepath
    except Exception as e:
        print(f"下载失败: {paper.title[:30]}... 错误: {e}")
    return None