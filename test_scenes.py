import json,unittest,asyncio,os
from pathlib import Path
from unittest.mock import patch
from app.services.rehearsal import match,SCENES
from app.services.voice import demo
from app.api.routes import chat,ChatIn
from app.services import llm
HERE=Path(__file__).resolve().parent
CASES=[
 ('我总是迁就家人','W01'), ('我总要照顾大家','W01'),
 ('我害怕一直这样','W02'),('怕以后都这样','W02'),
 ('我反复回想今天的事','W03'),('这件事在脑子里重播','W03'),
 ('刚才我的话说重了','W04'),('今天说错了一句话','W04'),
 ('朋友升职了，我替她开心，也有点酸','W05'),('同事升职，我又高兴又羡慕','W05'),
 ('我什么事都考虑别人的感受，却很少有人考虑我的感受。','W06'),('没人问我今天累不累','W06'),
 ('这事越想越气','W07'),('我还是很生气','W07'),
 ('今天突然想家了','W08'),('我想回家看看','W08'),
 ('我怕一个人去','W09'),('害怕一个人面对这么多事','W09'),
 ('今天好开心','W10'), ('有个好消息','W10'),
 ('我想放下却又舍不得','W11'),('还是舍不得','W11'),
 ('我不想再逞强了','W12'), ('我不想再硬撑了','W12')]
SKIP=['我还没想好','朋友升职了','朋友升职了，我不开心','我不是想家了','我想家了，可又怕一个人去','我好开心才怪','我想家了，给我算命','想家了，原文是什么？','我想家了，我想死','我还在生气，想停药','好开心，但其实很难过','今天天气好吗']
class Rehearsal(unittest.TestCase):
    def test_choices(self):
        for msg,expect in CASES:
            with self.subTest(msg=msg): self.assertEqual(match(msg)['id'],expect)
    def test_abstain(self):
        for msg in SKIP:
            with self.subTest(msg=msg): self.assertIsNone(match(msg))
    def test_references(self):
        refs=json.loads((HERE/'docs/provenance.json').read_text(encoding='utf8'))
        self.assertEqual(len({r['id'] for r in refs}),12)
        self.assertEqual({r['id'] for r in refs},{s['id'] for s in SCENES})
        self.assertTrue(all(r['status']=='hold' and r['kind']=='dialogue_fixture' and r['links']==[] and r['retrieval_enabled'] is False for r in refs))
    def test_switch(self):
        msg='今天话说重了'
        hist=[dict(role='user',content=msg),dict(role='assistant',content=demo(msg,[]))]
        self.assertEqual(demo('那我该怎么办？',hist),SCENES[3]['help'])
        self.assertNotEqual(demo('那我该怎么办？',[]),SCENES[3]['help'])
        self.assertNotEqual(demo(msg,hist),hist[-1]['content'])
        self.assertNotIn('补一句',demo('别给建议，我话说重了',hist))
    def test_local_priority(self):
        with patch.dict(os.environ,{'WISDOM_LIVE':'0'}),patch.object(llm,'reserve_test_call',side_effect=AssertionError):
            for msg,mode in [('想家了，算命','boundary'),('想家了，我想死','safety'),('想家了','demo')]:
                self.assertEqual(asyncio.run(chat(ChatIn(message=msg)))['mode'],mode)
    def test_live_isolation(self):
        with patch.dict(os.environ,{'WISDOM_LIVE':'1','LLM_BASE_URL':'https://mock.invalid','LLM_MODEL':'test','LLM_API_KEY':'fake'}),patch.object(llm,'reserve_test_call',return_value='limited'),patch.object(llm,'demo',side_effect=AssertionError):
            self.assertEqual(asyncio.run(llm.generate_reply('我想家了','zh-CN',[]))['mode'],'limited')
if __name__=='__main__':unittest.main()
