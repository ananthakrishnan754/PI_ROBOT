import pexpect

try:
    child = pexpect.spawn('ssh -o StrictHostKeyChecking=accept-new rob2@10.61.132.53', timeout=10)
    
    i = child.expect(['(?i)password:', '(?i)are you sure you want to continue connecting', pexpect.EOF, pexpect.TIMEOUT])
    if i == 1:
        child.sendline('yes')
        child.expect('(?i)password:')
        child.sendline('1979')
    elif i == 0:
        child.sendline('1979')
    else:
        print("Failed to connect.")
        exit(1)
        
    child.expect(r'\$')
    print("Logged in!")
    child.sendline('ps aux | grep python')
    child.expect(r'\$')
    print(child.before.decode())
    
    child.sendline('grep -r -i "udp_port\\|imu_port\\|LAPTOP_IP\\|socket" /home/rob2/ || true')
    child.expect(r'\$')
    print(child.before.decode())
    
    child.sendline('exit')
except Exception as e:
    print(e)
