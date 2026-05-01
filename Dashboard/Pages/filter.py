import streamlit as st
import seaborn as sns 
import plotly.express as px

st.title('Dashboard Filter')

df=sns.load_dataset('titanic')

st.header('Titanic Dataset Analysis')
st.markdown('This is a simple dashboard to analyze the Titanic dataset')

st.dataframe(df,use_container_width=True)    #this is for show the dataframe  #use container width is for the size

st.sidebar.title('Filter Options')                         #this adds an option "filter" in the dashboard 
st.sidebar.markdown('Select options to filter the dataset')

#gender filter
gender=st.sidebar.multiselect(           #this is for add an option in the dashboard gender filter
    "Gender",                            #we take multiselect for taking female or male because female maleis not a range
    options=df['sex'].unique(),
    default=df['sex'].unique()
)
#passenger class filter
pclass=st.sidebar.multiselect(                     #this add passenger class option in the dashboard
    "pclass",                            #here we take multiselect to choose class option because class has 1st 2nd,3rd class its a range
    options=df['pclass'].unique(),
    default=df['pclass'].unique()
)

#age filter
min_age,max_age=st.sidebar.slider(           #here we use slider because age has a range
    "Age",
    min_value=int(df['age'].min()),         #min automatically take minimum value 
    max_value=int(df['age'].max()),         #max automatically take maximum value
    value=(int(df['age'].min()),int(df['age'].max()))
)


#filtering dataset
filtered_df=df[(df['sex'].isin(gender))& (df['pclass'].isin(pclass))& (df['age']>=min_age)&(df['age']<=max_age)]       #isse hum wahi gender select karenge jo dataset me hai

st.header('Filtered Dataset')
st.dataframe(filtered_df)           #to run is code run on terminal #cd dashboard then streamlit run home.py

st.markdown('### Gender distribution')          #graph of Gender Distribution
gender_count=filtered_df['sex'].value_counts()
fig=px.pie(names=gender_count,values=gender_count.values,title="Gender Distribution")
st.plotly_chart(fig,use_container_width=True)

st.markdown('### Age distribution histogram')     #graph of age distribution
fig2=px.histogram(filtered_df,x='age' ,title="Age Distribution",nbins=50)
st.plotly_chart(fig2,use_container_width=True)