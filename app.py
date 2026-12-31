import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title='Foundations of Linear Algebra', page_icon='📐', layout='wide')
st.title('Exploring Fields, Scalars and Vectors in Linear Algebra')
page = st.sidebar.radio('Navigation', ['Home', 'Fields and Field Axioms', 'Scalar Operations', 'Vector Operations', 'Vector Visualization', 'Real-World Applications', 'Conclusion'])

def vector(label, defaults):
    st.subheader(label)
    return np.array([st.number_input(f'{label} - {axis}', value=float(v)) for axis,v in zip('XYZ', defaults)])

if page == 'Home':
    st.header('Introduction to Linear Algebra')
    st.write('Linear algebra studies vectors, scalars and their operations. It supports computer graphics, data representation and machine learning.')
    a,b,c = st.columns(3)
    a.metric('Core concepts',3); b.metric('Field axiom groups',8); c.metric('Applications',3)
    st.markdown('''### Project Objectives
- Understand fields and field axioms.
- Explore scalar and vector operations.
- Visualize vectors graphically.
- Demonstrate applications in Computer Science, Data Science and Machine Learning.''')
elif page == 'Fields and Field Axioms':
    st.header(page)
    st.write('A field is a set with addition and multiplication satisfying the field axioms, including additive inverses and multiplicative inverses for nonzero elements. Examples: rational, real and complex numbers. Integers are not a field.')
    a=st.number_input('a',value=4.0); b=st.number_input('b',value=2.0); c=st.number_input('c',value=3.0)
    if st.button('Demonstrate Field Axioms'):
        rows=[('Closure',f'a+b = {a+b}; ab = {a*b}'),('Commutativity',f'Addition: {np.isclose(a+b,b+a)}; multiplication: {np.isclose(a*b,b*a)}'),('Associativity',f'Addition: {np.isclose((a+b)+c,a+(b+c))}; multiplication: {np.isclose((a*b)*c,a*(b*c))}'),('Additive identity',f'a+0 = {a+0}'),('Multiplicative identity',f'a×1 = {a}'),('Additive inverse',f'a+(-a) = {a-a}'),('Multiplicative inverse',f'a×(1/a) = {a*(1/a)}' if a else 'Undefined for zero'),('Distributivity',f'a(b+c) = {a*(b+c)}; ab+ac = {a*b+a*c}')]
        for name,result in rows:
            st.subheader(name); st.write(result)
        st.caption('These floating-point examples illustrate axioms of the real field; they do not constitute a general proof.')
elif page == 'Scalar Operations':
    st.header(page); st.write('A scalar is a single element of the underlying field.')
    a=st.number_input('First scalar',value=10.0); b=st.number_input('Second scalar',value=5.0)
    op=st.selectbox('Operation',['Addition','Subtraction','Multiplication','Division'])
    if st.button('Calculate'):
        if op=='Division' and b==0: st.error('Division by zero is undefined.')
        else: st.success(f'Result: {dict(Addition=lambda:a+b,Subtraction=lambda:a-b,Multiplication=lambda:a*b,Division=lambda:a/b)[op]()}')
elif page == 'Vector Operations':
    st.header(page); st.write('A vector can be represented as an ordered array of scalar components.')
    c1,c2=st.columns(2)
    with c1: A=vector('Vector A',[2,3,4])
    with c2: B=vector('Vector B',[1,2,3])
    k=st.number_input('Scalar multiplier',value=2.0)
    if st.button('Perform Vector Operations'):
        for name,value in [('Vector A',A),('Vector B',B),('Addition',A+B),('Subtraction',A-B),('Scalar multiplication',k*A),('Dot product',np.dot(A,B)),('Magnitude of A',np.linalg.norm(A)),('Magnitude of B',np.linalg.norm(B))]: st.write(name, value)
elif page == 'Vector Visualization':
    st.header(page)
    x=st.slider('X component',-10,10,3); y=st.slider('Y component',-10,10,4); k=st.slider('Scalar multiplier',-5,5,2)
    V=np.array([x,y]); R=k*V
    fig,ax=plt.subplots(figsize=(7,5))
    for v,color,label in [(R,'green','Scaled vector'),(V,'blue','Original vector')]:
        ax.quiver(0,0,*v,angles='xy',scale_units='xy',scale=1,color=color,label=label)
    limit=max(10,*abs(V),*abs(R))+2
    ax.set(xlim=(-limit,limit),ylim=(-limit,limit),xlabel='X',ylabel='Y',title='Scalar multiplication of vectors'); ax.set_aspect('equal'); ax.axhline(0,color='black'); ax.axvline(0,color='black'); ax.grid(); ax.legend()
    st.pyplot(fig); plt.close(fig)
    st.write('Original vector',V,'Scaled vector',R); st.write('Original magnitude',np.linalg.norm(V),'Scaled magnitude',np.linalg.norm(R))
elif page == 'Real-World Applications':
    st.header(page)
    choice=st.selectbox('Application',['Computer Science - Object Movement','Data Science - Student Marks','Machine Learning - Feature Similarity'])
    if choice.startswith('Computer'):
        P=np.array([st.number_input('Initial X',value=2.0),st.number_input('Initial Y',value=3.0)])
        D=np.array([st.number_input('Movement X',value=4.0),st.number_input('Movement Y',value=2.0)])
        st.write('Initial position',P,'Movement vector',D,'Final position',P+D)
    elif choice.startswith('Data'):
        subjects=['Mathematics','Science','English']; marks=np.array([st.slider(s,0,100,v) for s,v in zip(subjects,[85,90,80])])
        st.write('Marks vector',marks,'Total',np.sum(marks),'Average',np.mean(marks))
        fig,ax=plt.subplots(); ax.bar(subjects,marks); ax.set_ylim(0,100); ax.set_ylabel('Marks'); st.pyplot(fig); plt.close(fig)
    else:
        A=np.array([st.number_input('A feature 1',value=4.0),st.number_input('A feature 2',value=5.0)])
        B=np.array([st.number_input('B feature 1',value=3.0),st.number_input('B feature 2',value=4.0)])
        d=np.linalg.norm(A)*np.linalg.norm(B)
        if d: st.success(f'Cosine similarity: {np.dot(A,B)/d:.4f}')
        else: st.warning('Similarity is undefined for zero vectors.')
else:
    st.header('Conclusion'); st.write('Fields, scalars and vectors provide the mathematical foundations for computational applications. This project connects theory with numerical demonstrations and visualization.')
st.sidebar.caption('Academic Project | Module 1')
