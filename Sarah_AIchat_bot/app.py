import re, math
import streamlit as st
from collections import Counter

st.set_page_config(page_title='Sarah AIchat bot | SFDA Demo', page_icon='💬', layout='wide')
DOCS = {
 'P01.1': 'خدمة فسح المنتجات الغذائية المستوردة تتيح تقديم طلب فسح المنتجات الغذائية.',
 'P01.2': 'متطلبات فسح المنتجات الغذائية: استكمال بيانات المنتجات وإرفاق المستندات المطلوبة.',
 'P01.3': 'متابعة حالة طلب الفسح باستخدام رقم الطلب.',
 'P02.1': 'خدمة الإبلاغ عن الأعراض الجانبية المرتبطة باستخدام الأدوية.',
 'P02.2': 'البيانات المطلوبة للإبلاغ عن الأعراض الجانبية: معلومات الدواء ووصف الأعراض.',
 'P02.3': 'معالجة البلاغ: مراجعة وتقييم المعلومات المقدمة عن الأعراض الجانبية.',
 'P03.1': 'خدمة تسجيل الأجهزة والمستلزمات الطبية.',
 'P03.2': 'متطلبات تسجيل الأجهزة الطبية: استكمال بيانات الجهاز وإرفاق الوثائق المطلوبة.',
 'P03.3': 'متابعة حالة طلب تسجيل الجهاز الطبي والاطلاع على الملاحظات.',
 'P31.2': 'تقديم نسخة ورقية من المستندات المطلوبة.'}
ACTIVE = set(DOCS) - {'P31.2'}

def normalise(t):
    t=t.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789'))
    t=re.sub(r'[\u064B-\u0652\u0640]', '', t)
    return re.sub('[أإآ]', 'ا', t).replace('ة','ه').replace('ى','ي').lower()

def tokenize(t):
    return [w for w in re.findall(r'\w+',normalise(t)) if w not in {'ما','هل','كيف','في','عن','من','على','و','كم','هي','هو'}]

def search(q):
    corpus={r:tokenize(DOCS[r]) for r in sorted(ACTIVE)}
    n=len(corpus); avg=sum(map(len,corpus.values()))/n
    scores={}
    for r,words in corpus.items():
        c=Counter(words); score=0
        for w in set(tokenize(q)):
            df=sum(w in d for d in corpus.values()); tf=c[w]
            score+=math.log(1+(n-df+.5)/(df+.5))*tf*2.5/(tf+1.5*(.25+.75*len(words)/avg))
        scores[r]=score
    return sorted(scores.items(),key=lambda x:-x[1])

def check(answer,given,expected):
    refs=re.findall(r'\[([^\[\]]+)\]',answer)
    return {'Cited':bool(refs),'Exists':bool(refs) and all(r in DOCS for r in refs),'Given':bool(refs) and all(r in given for r in refs),'In Force (simulated)':bool(refs) and all(r in ACTIVE for r in refs),'Supports (exact text)':bool(expected) and expected in answer and any(expected in DOCS.get(r,'') for r in refs)}


# Public-facing interface — training prototype
st.markdown("""<style>
.stApp {background:#f5f8f6; color:#173b32;}
[data-testid="stMainBlockContainer"] {max-width:1050px;}
[data-testid="stChatMessage"] {direction:rtl;text-align:right;background:white;border:1px solid #e0e9e3;border-radius:16px;}
[data-testid="stMarkdownContainer"] p {direction:rtl;text-align:right;}
.stButton button {border-radius:12px;border:1px solid #b8d2c5;color:#145b46;background:white;}
.stButton button:hover {border-color:#16805e;color:#16805e;}
.hero {background:linear-gradient(120deg,#075b46,#17866a);color:white;padding:28px;border-radius:18px;direction:rtl;text-align:right;}
.hero h1 {color:white;margin:0;font-size:2rem;}
.hero p {color:#e0f5eb;margin:8px 0;}
</style>""",unsafe_allow_html=True)
st.markdown("""<div class="hero"><p>الهيئة العامة للغذاء والدواء | SFDA</p><h1>Sarah AIchat bot</h1><p>المساعد الذكي للمستثمرين والمستهلكين</p><small>نموذج تدريبي غير رسمي</small></div>""",unsafe_allow_html=True)
st.caption('عرض تدريبي مستقل — المحتوى افتراضي وليس إرشادات رسمية معتمدة من الهيئة.')
DOCS.update({
'C01.1':'للإبلاغ عن مشكلة في منتج غذائي، جهّز اسم المنتج ووصف المشكلة وتفاصيلها المتاحة، ثم راجع قناة البلاغات الرسمية.',
'C01.2':'للاستفسار عن سلامة منتج غذائي، راجع بيانات الملصق الغذائي وتعليمات الحفظ وتاريخ الصلاحية، واستشر القنوات الرسمية عند الحاجة.',
'C02.1':'للإبلاغ عن مشكلة في جهاز طبي، جهّز بيانات الجهاز ووصف المشكلة وتواصل مع قناة البلاغات الرسمية.',
'C02.2':'للاستفسار عن دواء، يمكن مراجعة النشرة الدوائية المعتمدة أو سؤال الصيدلي أو الطبيب.'})
ACTIVE.update({'C01.1','C01.2','C02.1','C02.2'})
EXAMPLES={
'مستثمر': [('ما متطلبات فسح المنتجات الغذائية؟','P01.2'),('كيف أتابع حالة طلب الفسح؟','P01.3'),('ما متطلبات تسجيل الأجهزة الطبية؟','P03.2'),('كيف أتابع طلب تسجيل الجهاز الطبي؟','P03.3'),('كيف أقدم طلب تسجيل دواء؟',None)],
'مستهلك': [('كيف أبلغ عن الأعراض الجانبية للأدوية؟','P02.1'),('ما البيانات المطلوبة للإبلاغ عن الأعراض الجانبية؟','P02.2'),('كيف أبلغ عن مشكلة في منتج غذائي؟','C01.1'),('كيف أبلغ عن مشكلة في جهاز طبي؟','C02.1'),('كيف أستفسر عن سلامة منتج غذائي؟','C01.2'),('كيف أستفسر عن دواء؟','C02.2')]}
if 'history' not in st.session_state: st.session_state.history=[]
role=st.radio('نوع المستفيد',['مستثمر','مستهلك'],horizontal=True)
if st.session_state.get('last_role')!=role:
    st.session_state.history=[]; st.session_state.last_role=role

def respond(q):
    ranked=search(q)
    known={normalise(x):r for x,r in EXAMPLES[role]}
    key=normalise(q)
    if re.search(r'\d{6}',key) or (key in known and known[key] is None):
        return 'لا تتوفر بيانات كافية لهذا الاستفسار في النموذج التدريبي. يرجى مراجعة القنوات الرسمية للهيئة.',None
    ref,score=ranked[0]
    if key in known:
        ref=known[key]
        given=[ref]
    else:
        given=[r for r,s in ranked[:3] if s>0]
        if score<3 or len(set(tokenize(q)) & set(tokenize(DOCS[ref])))<2:
            return 'عذراً، لا تتوفر معلومات كافية للإجابة بدقة. يرجى توضيح الاستفسار أو مراجعة القنوات الرسمية للهيئة.',None
    answer=f'{DOCS[ref]} [{ref}]'
    if all(check(answer,given,DOCS[ref]).values()): return DOCS[ref],ref
    return 'تعذر التحقق من الإجابة. يرجى مراجعة القنوات الرسمية.',None

st.markdown('#### كيف يمكنني مساعدتك؟')
with st.chat_message('assistant',avatar='🤖'):
    st.write('مرحباً بك، أنا سارة، مساعدتك الذكية التجريبية. اختاري أحد الاستفسارات أو اكتبي سؤالك.')
selected=None
cols=st.columns(2)
for i,(question,_) in enumerate(EXAMPLES[role]):
    if cols[i%2].button(question,key=f'{role}_{i}',use_container_width=True): selected=question
q=st.chat_input('اكتب استفسارك هنا...') or selected
if q:
    answer,ref=respond(q)
    st.session_state.history.append((q,answer,ref))
for question,answer,ref in st.session_state.history:
    with st.chat_message('user'): st.write(question)
    with st.chat_message('assistant',avatar='🤖'):
        st.write(answer)
        if ref: st.caption(f'المصدر التدريبي: {ref}')
        else: st.markdown('[الموقع الرسمي للهيئة](https://www.sfda.gov.sa/)')
if st.button('محادثة جديدة'):
    st.session_state.history=[]; st.rerun()
with st.expander('لوحة الاختبارات التقنية — للعرض التدريبي'):
    raw=st.text_input('اختبار توحيد النص العربي','الأَجْهِزَة الطِّبِّيَّة رقم ١٢٣٤٥٦')
    st.write(normalise(raw))
    cases={'مرجع صحيح':('إرفاق المستندات المطلوبة. [P01.2]',['P01.2'],'إرفاق المستندات المطلوبة'),'مرجع مستبدل':('تقديم نسخة ورقية من المستندات المطلوبة. [P31.2]',['P01.2','P31.2'],'إرفاق المستندات المطلوبة'),'مرجع مختلق':('معلومات الدواء. [P99.1]',['P02.2'],'معلومات الدواء')}
    case=st.selectbox('اختبار المراجع',list(cases)); a,g,e=cases[case]
    checks=check(a,g,e); st.json(checks)
    st.write('Accepted' if all(checks.values()) else 'Rejected')
    tests=[(q,r) for group in EXAMPLES.values() for q,r in group if r]
    ranks=[]
    for question,gold in tests:
        refs=[r for r,s in search(question) if s>0][:5]
        ranks.append(refs.index(gold)+1 if gold in refs else None)
    c1,c2,c3=st.columns(3); n=len(ranks)
    c1.metric('Hit@1',f'{sum(r==1 for r in ranks)/n:.0%}')
    c2.metric('Hit@5',f'{sum(r is not None for r in ranks)/n:.0%}')
    c3.metric('MRR@5',f'{sum(1/r if r else 0 for r in ranks)/n:.3f}')
    st.caption('اختبار BM25 على بيانات تدريبية صغيرة. الإجابات المقترحة تستخدم مراجع محددة مسبقاً؛ الأسئلة الحرة تستخدم BM25. لا يوجد LLM أو ربط بأنظمة الهيئة.')
