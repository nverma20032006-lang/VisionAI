import streamlit as st
from PIL import Image
from model import caption
st.set_page_config(page_title='VisionAI',page_icon='◈',layout='wide')
with open('style.css') as f: st.markdown('<style>'+f.read()+'</style>',unsafe_allow_html=True)
with st.sidebar:
 st.title('◈ VisionAI')
 st.caption('INTELLIGENT VISION')
 st.markdown('### Image Captioning\nBLIP · Computer Vision · NLP')
 st.info('Independent deep learning project')
st.caption('WORKSPACE / IMAGE CAPTIONING')
st.title('Turn images into words.')
st.write('Transform visual information into meaningful descriptions using artificial intelligence.')
a,b,c=st.columns(3)
a.metric('AI MODEL','BLIP'); b.metric('TECHNOLOGY','Deep Learning'); c.metric('TASK','Vision + NLP')
l,r=st.columns(2)
with l:
 st.subheader('01 · Upload image')
 f=st.file_uploader('Choose an image',type=['jpg','jpeg','png','webp'])
 if f:
  im=Image.open(f).convert('RGB'); st.image(im,use_container_width=True)
 go=st.button('✦ Generate Caption',type='primary',use_container_width=True,disabled=not f)
with r:
 st.subheader('02 · AI generated caption')
 if go:
  try:
   with st.spinner('Analyzing image…'): st.session_state['caption']=caption(im)
  except Exception as e: st.error(str(e))
 result=st.session_state.get('caption','')
 if result:
  st.code(result,language=None); st.download_button('Export caption',result,'caption.txt')
 else: st.info('Your generated image description will appear here.')
st.divider(); st.markdown('**How VisionAI works**  \nImage input → Visual encoder → Text decoder → Caption')
