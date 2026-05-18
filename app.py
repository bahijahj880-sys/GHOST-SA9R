import requests, os, sys, jwt, json, time, urllib3, _7aMa_Pb2, datetime, socket, threading, random
from protobuf_decoder.protobuf_decoder import Parser
from x7m import *
from datetime import datetime
from google.protobuf.timestamp_pb2 import Timestamp
from concurrent.futures import ThreadPoolExecutor
from threading import Thread
from flask import Flask, request, jsonify
from flask_cors import CORS

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)  

connected_clients = {}
connected_clients_lock = threading.Lock()

app = Flask(__name__)
CORS(app)

class SimpleAPI:
    def __init__(self):
        self.running = True
        self.team_data_cache = {}
        
    def process_ghost_command(self, teamcode, name):
        try:
            if not ChEck_Commande(teamcode):
                return {"error": "invalid teamcode bro"}
            
            with connected_clients_lock:
                if not connected_clients:
                    return {"error": "accs not working btw"}
                
                clients_list = list(connected_clients.values())
                master_client = clients_list[0]
                team_data_result = self.get_team_data(master_client, teamcode)
                
                if not team_data_result["success"]:
                    return {"error": "m9drtch na5od secret bro"}
                
                team_id = team_data_result["team_id"]
                secret_key = team_data_result["secret_key"]
                
            success_count = 0
            for client in clients_list:
                if client.Send_GhosT(team_id, secret_key, teamcode, name):
                    success_count += 1
                    
            return {"chouf": f"Done Success send {success_count} Accs"}
        except Exception as e:
            return {"error": str(e)}

    def get_team_data(self, client, teamcode):
        if teamcode in self.team_data_cache:
            return self.team_data_cache[teamcode]
        res = client.Get_SeCret(teamcode)
        if res["success"]:
            self.team_data_cache[teamcode] = res
        return res

api_manager = SimpleAPI()
class FF_CLient:
    def __init__(self, Id, Pass):
        self.Id = Id
        self.Pass = Pass
        self.JwT_ToKen = None
        self.AutH_ToKen = None
        self.Header = None
        self.Sock = None
        self.running = True
        self.Key = None
        self.Iv = None
        self.Get_ToKen()
        
    def Get_ToKen(self):
        try:
            url = "https://freefireguest.com/guest/login"
            headers = {
                'Host': 'freefireguest.com',
                'accept': '*/*',
                'content-type': 'application/json',
                'user-agent': 'Mozilla/5.0 (Linux; Android 11; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Mobile Safari/537.36'
            }
            data = {"account_id": f"{self.Id}", "password": f"{self.Pass}"}
            response = requests.post(url, headers=headers, json=data, verify=False, timeout=15)
            if response.status_code == 200:
                res_json = response.json()
                if "jwt" in res_json:
                    self.JwT_ToKen = res_json["jwt"]
                    self.JwT_ToKen_ = res_json["jwt"].split('.')[1]
                    self.HAndLe_ToKen()
                else:
                    print(f"❌ [Acc: {self.Id}] Failed to get JWT token.")
            else:
                print(f"❌ [Acc: {self.Id}] Login failed HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ [Acc: {self.Id}] Error login: {e}")

    def HAndLe_ToKen(self):
        try:
            D_Jwt = jwt.decode(self.JwT_ToKen, options={"verify_signature": False})
            ip, port = D_Jwt["api_server"].split(":")
            ip2, port2 = D_Jwt["ep_server"].split(":")
            key = bytes.fromhex(DEc_AEs(D_Jwt["key"]))
            iv = bytes.fromhex(DEc_AEs(D_Jwt["iv"]))
            self.EncoDed_AccounT = hex(int(D_Jwt["account_id"]))[2:]
            self.TimE_HEx = hex(int(time.time()))[2:]
            self.Header = hex(len(self.JwT_ToKen_))[2:]
            length = len(self.EncoDed_AccounT)
            self.__ = '00000000'
            if length == 9: self.__ = '0000000'
            elif length == 8: self.__ = '00000000  '
            elif length == 10: self.__ = '000000'
            elif length == 7: self.__ = '000000000'
            
            self.Header = f'0115{self.__}{self.EncoDed_AccounT}{self.TimE_HEx}00000{self.Header}'
            self.FiNal_ToKen_0115 = self.Header + EnC_PacKeT(self.JwT_ToKen_, key, iv)
            self.AutH_ToKen = self.FiNal_ToKen_0115
            
            self.Connect_SerVer(self.JwT_ToKen, self.AutH_ToKen, ip, port, key, iv, ip2, port2)
        except Exception as e:
            print(f"❌ Error handling token: {e}")

    def Connect_SerVer(self, JwT_ToKen, AutH_ToKen, ip, port, key, iv, ip2, port2):
        try:
            self.Sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.Sock.connect((ip, int(port)))
            self.Sock.sendall(bytes.fromhex(AutH_ToKen))
            data = self.Sock.recv(1024)
            if data:
                with connected_clients_lock:
                    connected_clients[self.Id] = self
                print(f"✅ [Acc: {self.Id}] Connected & Registered Successfully.")
                self.Key, self.Iv = key, iv
                threading.Thread(target=self.Receive_Loop, daemon=True).start()
        except Exception as e:
            print(f"❌ [Acc: {self.Id}] Connection error: {e}")

    def Receive_Loop(self):
        while self.running:
            try:
                data = self.Sock.recv(2048)
                if not data: break
            except:
                break
        with connected_clients_lock:
            connected_clients.pop(self.Id, None)

    def Get_SeCret(self, teamcode):
        try:
            hax = f"0a070a05{hex(int(teamcode))[2:]}"
            pkk = bytes.fromhex(EnC_PacKeT(hax, self.Key, self.Iv))
            length_hex = hex(len(pkk))[2:].zfill(4)
            head = f"03a700000001{length_hex}"
            self.Sock.sendall(bytes.fromhex(head) + pkk)
            
            time.sleep(1.2)
            url = f"https://client.freefireguest.com/team/info?team_id={teamcode}"
            headers = {'Authorization': f'Bearer {self.JwT_ToKen}'}
            res = requests.get(url, headers=headers, verify=False, timeout=10)
            if res.status_code == 200:
                js = res.json()
                return {"success": True, "team_id": js.get("team_id"), "secret_key": js.get("secret_key")}
        except:
            pass
        return {"success": False}

    def Send_GhosT(self, team_id, secret_key, teamcode, name):
        try:
            msg = _7aMa_Pb2.MyMessage()
            msg.field21 = int(team_id)
            msg.field22 = bytes.fromhex(secret_key)
            msg.field23 = name.encode('utf-8')
            serialized_msg = msg.SerializeToString().hex()
            
            pkk = bytes.fromhex(EnC_PacKeT(serialized_msg, self.Key, self.Iv))
            length_hex = hex(len(pkk))[2:].zfill(4)
            head = f"03a800000001{length_hex}"
            self.Sock.sendall(bytes.fromhex(head) + pkk)
            return True
        except:
            return False

def load_accounts_from_file():
    accounts = []
    if os.path.exists('accs.txt'):
        with open('accs.txt', 'r') as file:
            for line in file:
                parts = line.strip().split('|')
                if parts and len(parts) >= 2:
                    accounts.append({'id': parts[0], 'password': parts[1]})
    return accounts

def start_account(account):
    try:
        FF_CLient(account['id'], account['password'])
    except Exception as e:
        print(f"Error starting account {account['id']}: {e}")

def StarT():
    accounts = load_accounts_from_file()
    with ThreadPoolExecutor(max_workers=5) as executor:
        executor.map(start_account, accounts)

@app.route('/')
def index():
    return jsonify({"msg": f"Welcome SA9R! Server is live 🟢. Use /ghost?tm=CODE&name=NAME or /ghost_chain?tm=START_CODE&count=5&name=NAME"})

@app.route('/ghost', methods=['GET'])
def ghost_command():
    teamcode = request.args.get('tm')
    name = request.args.get('name', 'SA9R')
    if not teamcode:
        return jsonify({"error": "Missing parameters"}), 400
    res = api_manager.process_ghost_command(teamcode, name)
    return jsonify(res)

@app.route('/ghost_chain', methods=['GET'])
def ghost_chain_command():
    start_code = request.args.get('tm')
    count = int(request.args.get('count', 5))
    name = request.args.get('name', 'SA9R')
    
    if not start_code:
        return jsonify({"error": "Missing parameters"}), 400
        
    try:
        start_code_int = int(start_code)
        chain_results = {}
        
        for i in range(count):
            current_code = str(start_code_int + i)
            res = api_manager.process_ghost_command(current_code, name)
            chain_results[current_code] = res
            
        return jsonify({"status": "Chain attack completed", "results": chain_results})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    t = Thread(target=StarT)
    t.start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port, debug=False)
    