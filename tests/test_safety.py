from app.services.safety import crisis_response,boundary_response
def test_divination_boundary():
 assert boundary_response('帮我算命看财运')
def test_crisis_phrase():
 assert crisis_response('我不想活了')
def test_normal_text_not_blocked():
 assert boundary_response('今天工作有点累') is None
 assert crisis_response('今天工作有点累') is None
