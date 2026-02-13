from datetime import datetime
import pandas as pd

def write_report(report_path, results):
    # 转换成 DataFrame
    df = pd.DataFrame(results)

    # 计算统计
    pass_count = len(df[df['status'] == 'Pass'])
    fail_count = len(df[df['status'] == 'Fail'])
    error_count = len(df[df['status'] == 'ERROR'])
    total = len(df)
    pass_rate = pass_count / total * 100 if total > 0 else 0

    # 生成 HTML
    html_content = f"""
       <!DOCTYPE html>
       <html>
       <head>
           <meta charset="UTF-8">
           <title>SSH 自动化测试报告</title>
           <style>
               body {{ font-family: Arial, sans-serif; margin: 30px; }}
               h1 {{ color: #333; }}
               .summary {{ background: #f5f5f5; padding: 20px; border-radius: 5px; margin-bottom: 30px; }}
               .pass {{ color: green; font-weight: bold; }}
               .fail {{ color: red; font-weight: bold; }}
               .error {{ color: orange; font-weight: bold; }}
               table {{ border-collapse: collapse; width: 100%; }}
               th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
               th {{ background-color: #4CAF50; color: white; }}
               tr:nth-child(even) {{ background-color: #f9f9f9; }}
           </style>
       </head>
       <body>
           <h1>🔧 SSH 自动化测试报告</h1>
           <div class="summary">
               <h2>📊 测试汇总</h2>
               <p>执行时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
               <p>✅ 通过: {pass_count}  |  ❌ 失败: {fail_count}  |  ⚠️ 错误: {error_count}</p>
               <p>📈 通过率: <span class="pass">{pass_rate:.1f}%</span></p>
           </div>

           <h2>📋 详细结果</h2>
           <table>
               <tr>
                   <th>指令</th>
                   <th>预期</th>
                   <th>实际结果</th>
                   <th>状态</th>
               </tr>
       """

    # 添加每一行测试结果
    for _, row in df.iterrows():
        status_class = row['status'].lower()
        html_content += f"""
               <tr>
                   <td>{row['command'][:50]}</td>
                   <td>{row.get('expect', '')}</td>
                   <td>{row['result'][:100]}</td>
                   <td class="{status_class}">{row['status']}</td>
               </tr>
           """

    html_content += """
           </table>
       </body>
       </html>
       """

    # 写文件
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(html_content)

    print(f"📄 HTML 报告已生成: {report_path}")