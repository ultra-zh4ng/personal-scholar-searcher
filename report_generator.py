import os
from datetime import datetime
from pathlib import Path

def generate_report(papers_data, filename="daily_report.md"):
    """生成 Markdown 格式的每日简报"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# 学术论文简报 (生成时间: {timestamp})\n\n")
        f.write(f"共筛选了 {len(papers_data)} 篇相关性论文。\n\n")
        
        # 排序：按分数从高到低
        sorted_papers = sorted(papers_data, key=lambda x: x['eval'].get('score', 0), reverse=True)
        
        for i, p in enumerate(sorted_papers, 1):
            score = p['eval'].get('score', 0)
            if score >= 7: # 高相关度论文，显示详细信息
                f.write(f"## 📌 第 {i} 篇: {p['paper'].title[:60]}...\n")
                f.write(f"- **相关性评分**: {score}/10\n")
                f.write(f"- **方法总结**: {p['eval'].get('method_summary', 'N/A')}\n")
                f.write(f"- **创新点**: {p['eval'].get('innovation', 'N/A')}\n")
                f.write(f"- **实验亮点**: {p['eval'].get('experiment_highlight', 'N/A')}\n")
                f.write(f"- **PDF 下载**: [点击下载]({p['local_path']})\n\n")
            else:
                # 低分论文，仅展示标题
                f.write(f"## 🔍 第 {i} 篇 (低相关度): {p['paper'].title[:60]}...\n")
                f.write(f"- 评分: {score}/10 (未深度分析)\n\n")
                
    return filename