import streamlit as st
import torch
from transformers import BlipProcessor, BlipForConditionalGeneration
@st.cache_resource
def load_model():
 name='Salesforce/blip-image-captioning-base'
 device='cuda' if torch.cuda.is_available() else 'cpu'
 return BlipProcessor.from_pretrained(name),BlipForConditionalGeneration.from_pretrained(name).to(device).eval(),device
def caption(image):
 processor,model,device=load_model()
 inputs=processor(images=image,return_tensors='pt').to(device)
 with torch.inference_mode(): output=model.generate(**inputs,max_new_tokens=50)
 return processor.decode(output[0],skip_special_tokens=True)
