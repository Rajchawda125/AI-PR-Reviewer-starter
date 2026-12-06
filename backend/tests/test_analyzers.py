from app.analyzers import analyze_python, analyze_cpp

def test_python_flags_eval_and_secret():
    code = 'password = "abc12345"\nresult = eval(user_input)\n'
    findings = analyze_python(code)
    assert any(f.title == "Use of eval()" for f in findings)
    assert any(f.title == "Possible hardcoded secret" for f in findings)

def test_cpp_flags_gets():
    findings = analyze_cpp("int main(){ gets(buf); }")
    assert any(f.title == "Unsafe gets() usage" for f in findings)
