from streamlit.testing.v1 import AppTest

def test_bot_replies():
    app = AppTest.from_file("chatbot.py", default_timeout=300)
    app.run()
    app.text_input[0].input("Say hello")
    app.button[0].click().run()

    assert not app.exception
    assert not app.error
    assert app.markdown[0].value.strip()
