import http.server, functools, gzip, os, json, hashlib, time, re, secrets, string
ROOT=os.path.dirname(os.path.abspath(__file__)); SHARES=os.path.join(ROOT,'shares')
os.makedirs(SHARES,exist_ok=True)
MAX_CODE=65536; TTL=30*86400
rate={}
def cleanup():
    now=time.time()
    try:
        for f in os.listdir(SHARES):
            p=os.path.join(SHARES,f)
            if now-os.path.getmtime(p)>TTL: os.remove(p)
    except OSError: pass
cleanup()
class H(http.server.SimpleHTTPRequestHandler):
    def client_ip(self):
        return self.headers.get('CF-Connecting-IP') or self.client_address[0]
    def send_json(self,obj,code=200):
        body=json.dumps(obj).encode()
        self.send_response(code); self.send_header('Content-Type','application/json')
        self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_POST(self):
        if self.path.split('?')[0]!='/api/share': return self.send_json({'error':'not found'},404)
        ip=self.client_ip(); now=time.time()
        hits=[t for t in rate.get(ip,[]) if now-t<3600]
        if len(hits)>=30: return self.send_json({'error':'rate limited'},429)
        try:
            n=int(self.headers.get('Content-Length',0))
            if n>MAX_CODE+1024: return self.send_json({'error':'too large'},413)
            code=json.loads(self.rfile.read(n)).get('code','')
        except Exception: return self.send_json({'error':'bad request'},400)
        if not isinstance(code,str) or not code.startswith('#g=') or len(code)>MAX_CODE:
            return self.send_json({'error':'invalid code'},400)
        hits.append(now); rate[ip]=hits
        digest=hashlib.sha256(code.encode()).hexdigest()
        sid=None
        for f in os.listdir(SHARES):
            p=os.path.join(SHARES,f)
            try:
                if hashlib.sha256(open(p,'rb').read()).hexdigest()==digest: sid=f; os.utime(p); break
            except OSError: pass
        if not sid:
            alphabet=string.ascii_letters+string.digits
            while True:
                sid=''.join(secrets.choice(alphabet) for _ in range(7))
                if not os.path.exists(os.path.join(SHARES,sid)): break
            open(os.path.join(SHARES,sid),'w').write(code)
        cleanup()
        self.send_json({'id':sid,'url':'https://glaze.uyoungvision.cn/s/'+sid})
    def do_GET(self):
        rel=self.path.split('?')[0]
        m=re.fullmatch(r'/s/([A-Za-z0-9]{7})',rel)
        if m:
            p=os.path.join(SHARES,m.group(1))
            if os.path.isfile(p):
                os.utime(p)
                self.send_response(302); self.send_header('Location','/'+open(p).read().strip())
                self.send_header('Cache-Control','no-store'); self.end_headers(); return
            return self.send_json({'error':'link expired or not found'},404)
        f=self.send_head()
        if f:
            try: self.copyfile(f,self.wfile)
            finally: f.close()
        elif hasattr(self,'_body'):
            self.wfile.write(self._body); del self._body
    def send_head(self):
        rel=self.path.split('?')[0]
        if rel=='/': rel='/index.html'
        path=self.translate_path(rel)
        if os.path.isfile(path) and 'gzip' in self.headers.get('Accept-Encoding',''):
            data=open(path,'rb').read()
            if len(data)>1024:
                body=gzip.compress(data,6)
                self.send_response(200)
                self.send_header('Content-Type',self.guess_type(path))
                self.send_header('Content-Encoding','gzip')
                self.send_header('Content-Length',str(len(body)))
                self.send_header('Cache-Control','no-cache' if path.endswith('index.html') else 'public, max-age=604800')
                self.end_headers(); self._body=body; return None
        return super().send_head()
    def end_headers(self):
        if not hasattr(self,'_body') and self.command=='GET' and not self.path.startswith('/s/'):
            self.send_header('Cache-Control','no-cache' if self.path in ('/','/index.html') else 'public, max-age=604800')
        super().end_headers()
    def log_message(self,*a): pass
http.server.ThreadingHTTPServer(('127.0.0.1',8898),functools.partial(H,directory=ROOT)).serve_forever()
