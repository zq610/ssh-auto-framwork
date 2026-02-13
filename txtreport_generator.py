from datetime import datetime

def write_report(report_path,results):
    with open(report_path,'w',encoding='utf-8') as f:
        f.write("=" * 60 +"\n")
        f.write(f"测试报告\n")
        f.write(f"时间：{datetime.now().strftime('%Y-%m_%d %H:%M:%S')}\n")
        f.write("=" * 60 +"\n\n")

        for r in results:
            f.write(f"指令：{r['command']}\n")
            f.write(f"状态：{r['status']}\n")
            f.write(f"结果：{r['result'][:50]}\n")
            f.write("-" * 40 +"\n")
