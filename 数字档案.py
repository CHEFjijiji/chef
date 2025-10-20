import streamlit as st
import time

st.title('学生 小鸡大厨🐣 数字档案')
st.header('🏷️基本档案')
st.text('学生ID:23031310102')
st.markdown('注册时间：:yellow[2023-10-01 08:30:17]|精神状态：🚫绝对机密')
st.markdown('当前教室：:yellow[实训楼204]|安全等级：一般般')
st.header('📊 技能矩阵')

c1, c2, c3 = st.columns(3)
c1.metric(label="c语言", value="65%", delta="2%")
c2.metric(label="python", value="75%", delta="8%")
c3.metric(label="java", value="85%", delta="15%")

st.subheader('streamlit课程进度')
progress_text_1 = "任务进行中，请稍等"
my_bar = st.progress(0,text=progress_text_1)
time.sleep(0.5)
for precent in range(80,100):
    time.sleep(0.1)
    my_bar.progress(precent+1,text=f'{progress_text_1},当前进度{precent}%:⌛:')

for precent in range(80,100):
    time.sleep(0.05)
    my_bar.progress(precent+1,text=f'即将完成任务,当前进度{precent}%:😀:')


import pandas as pd 
import streamlit as st
data = {
    '任务':['学生数字档案','课程系统管理','数据图表展示'],
    '状态':['✅完成','⭕核验中','❎未完成'],
    '难度':['🟡⚪⚪⚪⚪','🟡🟡⚪⚪⚪','🟡🟡🟡⚪⚪'],
}
index = pd.Series(['2023-10-01', '2023-10-05', '2023-10-12'],name='日期')
df = pd.DataFrame(data, index=index)

st.subheader('📑任务日志')
st.table(df)

st.subheader('📑代码展示')
str='''
a=1
b=2
print(a+b)
'''

st.code(str, language=None)
st.caption('这是python代码')
st.code(str,language="python", line_numbers=True)


st.markdown('：:yellow[>>SYSTEM MESSAGE:]下一个任务目标已解锁')
st.markdown('：:yellow[>>TARGET:]课程管理系统')
st.markdown('：:yellow[>>COUNTDOWN:]2023-10-01')
st.text('系统状态：在线 连接状态：已加密')
