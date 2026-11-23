import random
from datetime import datetime

class Server:
    def __init__(self, hostname:int, os:str, deployYear:int, warrantyYear:int = 0, storageFree:int = 100):
        self.hostname = hostname
        self.os = os
        self.deployYear = deployYear
        self.warrantyYear = warrantyYear
        self.storageFree = storageFree
        pass

    def __str__(self):
        return f"{self.hostname} ({self.os}) - volné místo: {self.storageFree}%"

    def saveData(self):
        usage = random.randint(5,20)
        if self.storageFree >= usage:
            self.storageFree -= usage
            return f"Na server {self.hostname} se uložila data (zabráno {usage}%). Zbývá {self.storageFree}% volného místa."
        else:
            return f"Chyba: Na serveru {self.hostname} není míst! Potřeba {usage}%, ale k dispozici je jen {self.storageFree}%."

    def cleanDisk(self):
        filled = 100 - self.storageFree
        self.storageFree = 100
        return f"Disky na serveru {self.hostname} byly pročistěny. Uvolnilo se {filled}% místa"

    def warrantyCheck(self):
        if self.warrantyYear <datetime.now().year:
            return f"{self.hostname} skončila záruka v roce {self.warrantyYear}"
        else:
            return f"{self.hostname} je v záruce a zbývá {self.warrantyYear - datetime.now().year} let"


server1 = Server("Web-Main", "Ubuntu Linux", 2018, 2023, 64)
server2 = Server("DB-Cluster", "Windows Server", 2021) 
server3 = Server("Backup-NAS", "Debian Linux", 2015, 2020, 15)


print(server1)
print(server2)
print(server3)
print(40*"=")

print(server1.saveData())
print(server2.saveData())
print(server3.saveData())
print(40*"=")

print(server1.cleanDisk())
print(server2.cleanDisk())
print(server3.cleanDisk())
print(40*"=")

print(server1.warrantyCheck())
print(server2.warrantyCheck())
print(server3.warrantyCheck())
print(40*"=")



class ServerRoom:
    def __init__(self, name):
        self.name = name
        self.servers = []
        pass

    def addServer(self, server:Server):
        self.servers.append(server)
        return f"Do {self.name} byl přidá server {server.hostname} {server.os}"

    def showServers(self):
        if len(self.servers) == 0:
            print(f"{self.name} je prázdný")
        else: 
            print(f"servery v {self.name}: ")
            for server in self.servers:
                print("-->", server)

    def oldestServer(self):
        if len(self.servers) == 0:
            return None
        theOldest = min(self.servers, key=lambda s: s.deployYear)
        return theOldest

    def avgStorage(self):
        if len(self.servers) == 0:
            return 0
        return sum(server.storageFree for server in self.servers) / len(self.servers)

    def fullServers(self, limit:int = 30):
        full = []
        for server in self.servers:
            if server.storageFree < limit:
                full.append(server)
            return full

    def serversForReplacement(self):
        needReplacement = []
        for server in self.servers:
            if server.warrantyYear < datetime.now().year:
                needReplacement.append(server)
            return needReplacement

    def countOS(self, targetOS:str):
        found = []
        for server in self.servers:
            if server.hostname == targetOS:
                found.append(server)
            return len(found)

mistnost = ServerRoom("serverovna")

print(mistnost.addServer(server1))
print(mistnost.addServer(server2))
print(mistnost.addServer(server3))
print(40*"=")

print("---SERVERY---")
mistnost.showServers()