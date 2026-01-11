import psutil

class SecurityCore:
    def __init__(self):
        self.safe_ports = {80, 443, 22, 53, 67, 68}
        self.stats = {"closed_today": 0}

    def get_active_threats(self):
        threats = []
        for conn in psutil.net_connections(kind='inet'):
            if conn.status == 'LISTEN' and conn.laddr.port not in self.safe_ports:
                if conn.pid:
                    try:
                        proc = psutil.Process(conn.pid)
                        threats.append({'port': conn.laddr.port, 'pid': conn.pid, 'name': proc.name()})
                    except: continue
        return threats

    def allow_port(self, port):
        self.safe_ports.add(int(port))
        return True

    def kill_threat(self, pid):
        try:
            psutil.Process(pid).terminate()
            self.stats["closed_today"] += 1
            return True
        except: return False