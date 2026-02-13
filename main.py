from ssh_connector import connect_ssh
from command_executor import exec_command
from HTMLreport_generator import write_report
from csv_loader import load_commands

def main():
    host = "127.0.0.1"
    port = 22
    username = "zq159"
    password = "159280"
    csv_path = "commands.csv"
    report_path = "report.html"

    commands = load_commands(csv_path)
    print(f"📋 加载 {len(commands)} 条指令")

    ssh = connect_ssh(host, port, username, password)
    print("✅ SSH 连接成功")

    stdin, stdout, stderr = ssh.exec_command('cd ~ && pwd')
    print(stdout.read().decode())

    results = []
    for cmd in commands:
        status, result, error = exec_command(ssh, cmd['command'], cmd['expect'])
        results.append({
            'command': cmd['command'],
            'expect': cmd.get('expect', ''),
            'status': status,
            'result': result,
        })
        print(f"▶️ {cmd['command']} → {status}")

    ssh.close()

    # 5. 报告
    write_report(report_path, results)
    print(f"📄 报告已生成")

if __name__ == "__main__":
    main()
