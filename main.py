import config as cfg
from arxiv_fetcher import ArxivFetcher
from downloader import download_pdf
from llm_client import LLMClient
from filter_agent import FilterAgent
from report_generator import generate_report

def main():
    print("🚀 学术论文智能助理启动...")
    
    # 1. 初始化组件
    fetcher = ArxivFetcher(cfg.DEFAULT_QUERY, cfg.MAX_PAPERS)
    llm_client = LLMClient(cfg)
    filter_agent = FilterAgent(llm_client, cfg.DEFAULT_QUERY)
    
    # 2. 抓取论文
    print(f"🔍 正在搜索: {cfg.DEFAULT_QUERY} (最多 {cfg.MAX_PAPERS} 篇)")
    papers = fetcher.fetch_papers()
    results = []
    
    # 3. 循环处理每篇论文 (包含长链推理)
    print(f"📝 共抓取到 {len(papers)} 篇论文，开始进行 AI 评估...")
    for idx, paper in enumerate(papers):
        print(f"  正在评估 {idx+1}/{len(papers)}: {paper.title[:40]}...")
        
        # 3.1 初步评估 (打分配)
        eval_result = filter_agent.evaluate_paper(paper)
        score = eval_result.get('score', 0)
        
        # 3.2 如果分数高（>=7），则下载 PDF 并进行深度分析
        local_path = None
        deep_analysis = None
        if score >= 7:
            print(f"    ✅ 高相关度 ({score}/10)，正在下载 PDF...")
            local_path = download_pdf(paper, cfg.DOWNLOADS_DIR)
            print(f"    📥 下载完成: {local_path}")
            
            # 3.3 深度分析 (让 AI 消耗 Token 的关键环节)
            print(f"    🤖 正在进行长文深度分析...")
            deep_analysis = filter_agent.deep_analysis(paper)
            print(f"    ✅ 分析完成")
        else:
            print(f"    ⏭️ 低相关度 ({score}/10)，跳过下载与深度分析")

        # 记录结果
        results.append({
            'paper': paper,
            'eval': eval_result,
            'local_path': local_path,
            'deep_analysis': deep_analysis
        })
    
    # 4. 生成每日简报
    print(f"📊 正在生成报告: {cfg.REPORT_FILE}")
    generate_report(results, cfg.REPORT_FILE)
    print(f"✅ 完成！请查看 {cfg.REPORT_FILE} 获取今日简报。")

if __name__ == "__main__":
    main()