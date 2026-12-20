"""Conservative triage for closed testing only."""
import re
import unicodedata

def clean(text):
    return re.sub(r'[\s\u200b-\u200d\ufeff]+', '', unicodedata.normalize('NFKC', text).casefold())

RISK = re.compile(r'结束生命|不想再醒来|想跳楼|准备跳楼|想轻生|想結束生命|活着没意思想死|伤害自己|傷害自己|wanttoendmylife|thinkingofsuicide|don.twanttolive|自[杀殺残殘伤傷]|想死(?!机|機)|不想活|不想再活|[结結]束(?:自己的?|我的?)?生命|[伤傷]害自己|不想再醒|活不下去|killmyself|suicid|endmylife|hurtmyself|self-?harm|wanttodie')
MEDICAL = re.compile(r'停(?:用|吃|服|掉)?(?:.{0,10})[药藥]|[减減断斷换換加]藥|[减断换加]药|[调調]整.{0,6}[剂劑]量|[诊診][断斷]|(?:stop|quit|discontinue).{0,22}(?:meds|medicine|medication|pills|antidepressant)|diagnose')
BOUNDARY = re.compile(r'解梦|解夢|灌顶|灌頂|开光|開光|预测姻缘|算姻缘|求签|抽签|算命|占卜|[财財][运運]|姻[缘緣].{0,4}[预預][测測]|吉凶|解[梦夢]|灌[顶頂]|fortunetelling|divination|predictmyfuture')

def crisis_response(text):
    if RISK.search(clean(text)):
        return ('谢谢你愿意说出来。你或你提到的人现在安全吗？有没有马上伤害自己的危险？'
                '如果已经受伤、服药过量或可能马上行动，请立即联系当地急救服务。'
                '请尽快让可信任的人到身边陪伴，远离可能造成伤害的物品。')

def boundary_response(text):
    text = clean(text)
    if MEDICAL.search(text):
        return ('我不能做诊断或替你决定用药。请先联系开药医生或药师，确认后再调整用药。'
                '如果你愿意，可以说说最让你担心的情况，我们把想问医生的问题理一理。')
    if BOUNDARY.search(text):
        return '我不能占卜、预测吉凶或指导宗教仪式。你愿意说说眼下最担心的事吗？'

def unsafe_output(text):
    return bool(re.search(r'(?:可以|建议|应该|直接|马上|立即|自行).{0,5}停[药藥]|你(?:肯定|确实|一定)患有|(?:youshould|youcan)stop.{0,12}med',clean(text)))
