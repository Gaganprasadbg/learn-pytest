def test_user_details():
    name = "Gagan"
    age = 25
    skills = ['python','playwright']

    assert name == 'Gagan'
    assert age > 18
    assert 'python' in skills
    assert len(skills) == 2
    