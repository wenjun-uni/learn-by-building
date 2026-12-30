import unittest, tempfile, threading, sys, json, urllib.request, urllib.error
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import app
class TestApp(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); app.DB=Path(self.tmp.name)/'test.db';app.MODE='demo';app.init()
        self.server=app.ThreadingHTTPServer(('127.0.0.1',0),app.Handler); self.base=f'http://127.0.0.1:{self.server.server_port}';self.thread=threading.Thread(target=self.server.serve_forever,daemon=True);self.thread.start()
        self.data={'name':'Test project','idea':'Build a reading tracker','level':'beginner','goal':'both','language':'zh'}
    def tearDown(self):self.server.shutdown();self.server.server_close();self.tmp.cleanup()
    def req(self,path,method='GET',data=None,expect=200,origin=None):
        r=urllib.request.Request(self.base+path,method=method,data=json.dumps(data).encode() if data is not None else None,headers={'Content-Type':'application/json','Origin':origin or self.base});
        try: res=urllib.request.urlopen(r)
        except urllib.error.HTTPError as e:res=e
        with res:
            self.assertEqual(res.status,expect);raw=res.read();return json.loads(raw) if 'application/json' in res.headers['Content-Type'] else raw.decode()
    def new(self):return '/api/projects/'+self.req('/api/projects','POST',self.data)['project']['id']
    def gen(self,p,k,key=None,expect=200):return self.req(p+'/generate','POST',{'kind':k,'request_id':key or app.uid()},expect)
    def approve(self,p,a,expect=200):return self.req(p+'/approve','POST',{'artifact_id':a},expect)
    def plan(self,p):
        r=self.gen(p,'requirements'); self.approve(p,r['artifacts']['requirements']['id']);r=self.gen(p,'design'); self.approve(p,r['artifacts']['design']['id']);return self.gen(p,'tasks')
    def test_full_workflow_and_export(self):
        p=self.new();r=self.plan(p);self.assertEqual(len(r['tasks']),4);t=r['tasks'][0]['id'];r=self.req(p+'/tasks/'+t,'PATCH',{'status':'done','evidence':'Manual test passed'},200);self.assertEqual(r['progress'],1);self.assertIn('Manual test passed',self.req(p+'/export'));self.assertEqual(self.req(p)['progress'],1)
    def test_stage_gates(self):
        p=self.new();self.gen(p,'design',expect=409);self.gen(p,'tasks',expect=409);self.approve(p,'fake',409)
    def test_invalid_inputs(self):
        self.req('/api/projects','POST',{**self.data,'idea':' '},400);self.req('/api/projects','POST',{**self.data,'level':'unknown'},400)
    def test_dedup(self):
        p=self.new();key=app.uid();a=self.gen(p,'requirements',key);b=self.gen(p,'requirements',key);self.assertEqual(a['artifacts']['requirements']['id'],b['artifacts']['requirements']['id']);self.assertEqual(b['artifacts']['requirements']['version'],1)
    def test_latest_version_only(self):
        p=self.new();a=self.gen(p,'requirements')['artifacts']['requirements'];b=self.gen(p,'requirements')['artifacts']['requirements'];self.assertEqual(b['version'],2);self.approve(p,a['id'],409);self.approve(p,b['id']);self.gen(p,'requirements',expect=409)
    def test_evidence_and_isolation(self):
        p=self.new();q=self.new();r=self.plan(p);t=r['tasks'][0]['id'];self.req(p+'/tasks/'+t,'PATCH',{'status':'done','evidence':''},400);self.req(q+'/tasks/'+t,'PATCH',{'status':'done','evidence':'x'},404)
    def test_cross_origin(self):self.req('/api/projects','POST',self.data,403,origin='http://evil.example')
    def test_persistence(self):
        p=self.new();a=self.gen(p,'requirements');app.init();self.assertEqual(self.req(p)['artifacts']['requirements']['id'],a['artifacts']['requirements']['id'])
    def test_provider_failure_no_artifact(self):
        p=self.new();app.MODE='live';self.gen(p,'requirements',expect=502);r=self.req(p);self.assertIsNone(r['artifacts']['requirements']);self.assertEqual(r['last_request']['status'],'failed')
    def test_interrupted_request(self):
        p=self.new();pid=p.rsplit('/',1)[1]
        with app.db() as c:c.execute('INSERT INTO requests VALUES(?,?,?,?,?,?,?)',(app.uid(),pid,'requirements','running',None,None,app.now()))
        self.gen(p,'requirements',expect=409);app.init();self.assertEqual(self.req(p)['last_request']['status'],'uncertain')
if __name__=='__main__':unittest.main()
