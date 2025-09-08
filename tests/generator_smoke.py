
import ast, os
from app.generator.builder import render_bot_code

def _tpl_dir(project_root):
    return os.path.join(project_root, "app", "generator", "templates")

def test_smoke_start_command():
    blocks = [
        {"id":"c1","kind":"command","command":"start","next_id":"m1","parent_id":""},
        {"id":"m1","kind":"bot_message","text":"Привет 🙂","parent_id":""}
    ]
    code = render_bot_code(blocks, _tpl_dir(os.getcwd()))
    ast.parse(code)
    assert "Dispatcher" in code and "start_polling" in code

def test_inline_and_reply():
    blocks = [
        {"id":"m1","kind":"bot_message", "text":"Выберите:", "parent_id":""},
        {"id":"r1","kind":"reply_button", "parent_id":"m1", "text":"Начать ▶️", "next_id":"m2"},
        {"id":"i1","kind":"inline_button", "parent_id":"m1", "text":"Подробнее", "callback_data":"more", "next_id":"m3"},
        {"id":"m2","kind":"bot_message", "text":"ОК", "parent_id":""},
        {"id":"m3","kind":"bot_message", "text":"Детали", "parent_id":""},
    ]
    code = render_bot_code(blocks, _tpl_dir(os.getcwd()))
    ast.parse(code)
    assert "InlineKeyboardMarkup" in code and "ReplyKeyboardMarkup" in code

def test_fsm_soft():
    blocks = [
        {"id":"u1","kind":"user_text","text":"Ваше имя?","var_name":"name","fsm_state":"await_name","next_id":"m2","parent_id":""},
        {"id":"m2","kind":"bot_message","text":"Привет, {{name}}!","parent_id":""}
    ]
    code = render_bot_code(blocks, _tpl_dir(os.getcwd()))
    ast.parse(code)
    assert "StateFilter(None)" in code
    assert "Form" in code
