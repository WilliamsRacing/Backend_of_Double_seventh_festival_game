from fastapi import FastAPI
import uvicorn
from api_branches.user_register import login_users
from api_branches.set_username import set_name
from api_branches.user_avatar import user_router
from api_branches.set_secret_signal import secret_signal_set
from api_branches.post_answer import post_answer
from api_branches.img_to_url import upload_image
from api_branches.get_secret_signal import secret_signal_get
from api_branches.get_question import question_get
from api_branches.get_program import get_program
from api_branches.get_poster import poster_get
from api_branches.dismiss_partner import secret_signal_dismiss
from api_branches.del_secret_signal import secret_signal_del
from api_branches.del_question import question_delete
from api_branches.create_question import question_create
from api_branches.create_program import program_create
from api_branches.check_secret_signal import secret_signal_check
from api_branches.check_if_question_out import check_question_out
from api_branches.change_question import question_change
from api_branches.change_program import update_program
from api_branches.del_program import program_del
from api_branches.add_option import add_option
from api_branches.del_option import delete_option
from api_branches.change_option import change_option
from api_branches.get_avatar import user_avatar
from api_branches.get_image import question_image
from api_branches.post_example_program import example_create
from api_branches.get_example import get_example
app = FastAPI()


app.include_router(login_users, prefix="/login", tags=['用户隐式登录'])
app.include_router(set_name, prefix="/user-center", tags=['设置用户名'])
app.include_router(user_router, prefix="/user-center", tags=['设置头像'])
app.include_router(user_avatar, prefix="/user-center", tags=['获取头像'])
app.include_router(secret_signal_set, prefix="/user-center", tags=['设置暗号'])
app.include_router(secret_signal_get, prefix="/user-center",tags=['查询暗号'])
app.include_router(question_get, prefix="/program",tags=['查询题目'])
app.include_router(get_program, prefix="/program",tags=['查询自建题库'])
app.include_router(poster_get, prefix="/record", tags=['获取海报'])
app.include_router(question_image, prefix="/question", tags=['获取题目图像'])
app.include_router(secret_signal_dismiss, prefix="/user-center", tags=['解绑暗号'])
app.include_router(secret_signal_del, prefix="/user-center", tags=['删除暗号'])
app.include_router(question_delete, prefix="/question", tags=['删除问题'])
app.include_router(question_create,prefix="/question", tags=['用户创建问题'])
app.include_router(program_create,prefix="/program", tags=['用户创建题库'])
app.include_router(example_create,prefix="/example", tags=['管理员创建样板题库'])
app.include_router(get_example,prefix="/program", tags=['用户查询样板题库'])
app.include_router(secret_signal_check, prefix="/user-center", tags=['匹配暗号'])
app.include_router(post_answer,prefix="/program",tags=['用户提交答案'])
app.include_router(check_question_out, prefix="/program", tags=['判断是否出题'])
app.include_router(upload_image, prefix="/image", tags=['图床接口'])
app.include_router(question_change, prefix="/program", tags=['更改题目'])
app.include_router(program_del, prefix="/program", tags=['删除题库'])
app.include_router(update_program, prefix="/program", tags=['更改题库'])
app.include_router(add_option, prefix="/question", tags=['增加选项'])
app.include_router(change_option, prefix="/question", tags=['更改选项'])
app.include_router(delete_option, prefix="/question", tags=['删除选项'])
if __name__ == '__main__':
    uvicorn.run(app, host='127.0.0.1', port=8080)
