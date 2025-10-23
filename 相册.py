
import streamlit as st

st.set_page_config(page_title='终极一班',page_icon='📺')


images = [
    {
        'ur1':'https://frhj.tv/ko_one/images/top.jpg',
     'parm':' KO ONE !'
     },
    {
        'ur1':'https://occ-0-1001-1723.1.nflxso.net/dnm/api/v6/X194eJsgWBDE2aQbaNdmCXGUP-Y/AAAABe5HjPOkduFoFEdu0EgawVPANlJP8tcEwJst36KsilwFAN-GKRe4alm0RL62yRJdlHMxLoqKEzsjnz3Juj7LucA4fqFQ.jpg?r=fa8',
     'parm': 'DONG !'
     },
    {
        'ur1': 'https://i.gtimg.cn/qqlive/img/jpgcache/files/qqvideo/3/3xhzoa4yjjwliu7.jpg',
     'parm': 'KO ONE2 !'
     },
     {
        'ur1': 'https://p1.ssl.qhmsg.com/t01bf3eda1e4f450db4.jpg',
     'parm': 'KO ONE3 !'
     },    
      {
        'ur1':   'https://img04.sogoucdn.com/app/a/200861/565e8711f71f9b694ff5856ab814739d#900x506',
     'parm':'QIUQIU'
     }  ]  
if 'ind' not in st.session_state:
    st.session_state['ind'] = 0


def nextImg():
    st.session_state['ind'] = (st.session_state['ind'] + 1) % len(images)
    
st.image(images[st.session_state['ind']]['ur1'], caption=images[st.session_state['ind']]['parm'])

c1,c2 = st.columns(2)

def prevImg():
    st.session_state['ind'] = (st.session_state['ind'] - 1) % len(images)

with c1:
    st.button('上一张',on_click=prevImg,use_container_width=True)

with c2:
    st.button('下一张',on_click=nextImg,use_container_width=True)
