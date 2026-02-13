import time

def exec_command(ssh,command,expect,retries = 3,delay = 2):
    """
        try:
        stdin,stdout,stderr =  ssh.exec_command(command)
        result = stdout.read().decode().strip()
        error = stderr.read().decode().strip()
        if not result:
            status = "Fail"
        else:
             status = "Pass" if expect in result else "Fail"
        return status,result,error
    except Exception as e:
        return "ERROR",str(e),""
    """

    last_error = ""
    last_result = ""

    for attempt in range(1,retries+1):
        try:
            print(f" ⏳ 尝试第 {attempt}/{retries} 次")

            stdin, stdout, stderr = ssh.exec_command(command)
            result = stdout.read().decode().strip()
            error = stderr.read().decode().strip()

            if expect in result:
                print(f" ✅ 第 {attempt} 次成功")
                return "Pass",result,error
            else:
                print(f"  ⚠️ 第 {attempt} 次结果不符合预期")
                last_result = result
                last_error = error
        except Exception as e:
            print(f"  ❌ 第 {attempt} 次执行异常: {e}")
            last_error = str(e)

            # 不是最后一次尝试，就等一会再重试
        if attempt < retries:
            print(f"  💤 等待 {delay} 秒后重试...")
            time.sleep(delay)

            # 所有重试都失败
    print(f"  ❌ 重试 {retries} 次后仍然失败")
    return "FAIL", last_result, last_error