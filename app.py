import streamlit as st
from pathlib import Path
from datetime import date
from core import PRESETS, Supply, score, load, save, add_unique
st.set_page_config(page_title='ReadyKit',page_icon='🛡️',layout='wide')
PATH=Path(__file__).with_name('readiness.json')
if 'data' not in st.session_state: st.session_state.data=load(PATH)
data=st.session_state.data
st.title('ReadyKit | Emergency preparedness')
st.caption('A practical planner for students and families. Not an emergency response service.')
category=st.sidebar.selectbox('Emergency scenario',list(PRESETS))
items=data['checks'].setdefault(category,dict.fromkeys(PRESETS[category],False))
page=st.sidebar.radio('Workspace',['Dashboard','Contacts','Supply tracker'])
if page=='Dashboard':
    a,b,c=st.columns(3)
    a.metric('Readiness',f'{score(items)}%'); b.metric('Ready',sum(items.values())); c.metric('Pending',len(items)-sum(items.values()))
    st.progress(score(items)/100)
    st.subheader(category+' checklist')
    for i,name in enumerate(list(items)):
        left,right=st.columns([5,1])
        value=left.checkbox(name,value=items[name],key=f'{category}:{name}')
        if value!=items[name]:
            items[name]=value; save(PATH,data); st.rerun()
        if right.button('Remove',key=f'remove:{category}:{name}'):
            del items[name]; save(PATH,data); st.rerun()
    with st.form('new_item',clear_on_submit=True):
        name=st.text_input('Add a personal checklist item')
        if st.form_submit_button('Add item'):
            if add_unique(items,name): save(PATH,data); st.rerun()
            else: st.warning('Enter a non-empty, unique item.')
    missing=[n for n,v in items.items() if not v]
    st.subheader('Next steps'); st.write('\n'.join('- '+n for n in missing) or 'All listed items checked.')
    st.download_button('Download preparedness summary',f'{category}: {score(items)}%\nPending:\n'+'\n'.join(missing),'readiness.txt')
elif page=='Contacts':
    st.subheader('Emergency contacts')
    with st.form('contact',clear_on_submit=True):
        name=st.text_input('Contact name'); number=st.text_input('Phone number')
        if st.form_submit_button('Save contact'):
            if name.strip() and number.strip(): data['contacts'].append({'name':name.strip(),'phone':number.strip()}); save(PATH,data); st.rerun()
            else: st.warning('Both fields are required.')
    for i,contact in enumerate(data['contacts']):
        a,b=st.columns([5,1]); a.write(contact['name']+' — '+contact['phone'])
        if b.button('Delete',key=f'contact{i}'): data['contacts'].pop(i); save(PATH,data); st.rerun()
else:
    st.subheader('Supply expiry tracker')
    with st.form('supply',clear_on_submit=True):
        name=st.text_input('Supply name'); expiry=st.date_input('Expiry date',value=date.today())
        if st.form_submit_button('Save supply'):
            if name.strip(): data['supplies'].append({'name':name.strip(),'expiry':expiry.isoformat()}); save(PATH,data); st.rerun()
            else: st.warning('Enter a supply name.')
    for i,s in enumerate(data['supplies']):
        a,b=st.columns([5,1]); a.write(f"{s['name']} | {s['expiry']} | {Supply(**s).status()}")
        if b.button('Delete',key=f'supply{i}'): data['supplies'].pop(i); save(PATH,data); st.rerun()
st.caption('Checklist completion is not a guarantee of safety. Follow official local emergency guidance.')
