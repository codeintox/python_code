import psutil

def sys_health():
    cpu = psutil.cpu_stats()
    mem = psutil.virtual_memory()
    d_usage = psutil.disk_usage("/")

    stat = {
        "cpu" : cpu,
        "mem" : mem,
        "current_diretory" : {d_usage}
    }
    

 
    return stat