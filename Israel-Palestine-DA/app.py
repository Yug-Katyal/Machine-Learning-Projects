import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.sidebar.title('Israel-Palestine Conflict')
df=pd.read_csv('fatalities_isr_pse_conflict_2000_to_2023.csv')

no_of_events=len(df)
citizenship_counts = df['citizenship'].value_counts()
event_location_region = df['event_location_region'].value_counts()
hostilities_counts = df[df['took_part_in_the_hostilities']=='Yes']['citizenship'].value_counts()
no_hostilities_counts = df[df['took_part_in_the_hostilities']=='No']['citizenship'].value_counts()

st.sidebar.write('Number of events:', no_of_events)

col1,col2 = st.sidebar.columns(2)
col3,col4 = st.sidebar.columns(2)

with col1:
    st.subheader('Citizenship Counts')
    st.write(citizenship_counts)
with col2:
    st.subheader('Event Location')
    st.write(event_location_region)
with col3:
    st.subheader('Hostilities Counts')
    st.write(hostilities_counts)
with col4:
    st.subheader('No Hostilities')
    st.write(no_hostilities_counts)

weapons_counts = df['ammunition'].value_counts()
st.sidebar.write('Weapon Counts', weapons_counts)

#Data Analysis
st.title('Israel-Palestine Conflict Analysis')
st.write('Data',df)

col1,col2 = st.columns(2)
with col1:
    st.subheader('Type Of Injuries')
    type_of_injury = df['type_of_injury'].value_counts()
    st.bar_chart(type_of_injury,color='#7C0A02')

with col2:
    st.subheader('Gender-wise Distribution')
    gender = df['gender'].value_counts()
    st.bar_chart(gender)


col1,col2 = st.columns(2)
with col1:
    st.subheader('Age Summary Statistics')
    age = df['age'].describe()
    st.write(age)

with col2:
    st.subheader('Event Location Counts')
    event_location_count = df['event_location_region'].value_counts()
    st.bar_chart(event_location_count,color='#7C0A02')

col1,col2 = st.columns(2)

with col1:
    rescountbyreg = df.groupby('event_location_region')['place_of_residence'].nunique()
    st.subheader('Residence Count by Region')
    fig, ax = plt.subplots(figsize=(2,2))
    ax.pie(rescountbyreg,labels =rescountbyreg.index,autopct='%1.1f%%',startangle=90,
            textprops={'fontsize': 8})
    st.pyplot(fig)

with col2:
    regionavgage = df.groupby('event_location_region')['age'].mean()
    st.subheader('Average Age per Region')
    fig, ax = plt.subplots(figsize=(2,2))
    ax.pie(regionavgage,labels=regionavgage.index,autopct='%1.1f%%',startangle=90,textprops={'fontsize': 8})
    st.pyplot(fig)

col1,col2 = st.columns(2)
with col1:
    type_of_injury=df['type_of_injury'].value_counts()
    st.subheader('Type of Injuries')
    st.write(type_of_injury)
with col2:
    incbynationality = df.groupby('citizenship').size().reset_index(name='incident_count').sort_values(by='incident_count', ascending=False)
    st.subheader('Number of Incidents by Nation')
    st.write(incbynationality)

df['date_of_event'] = pd.to_datetime(df['date_of_event'])
df['year'] = df['date_of_event'].dt.year
df['month'] = df['date_of_event'].dt.month_name()  # Format month as month name
time_events = df.groupby(['year', 'month']).size().reset_index(name='incident_count')
time_events['year_month'] = time_events['month'] + ' ' + time_events['year'].astype(str)
st.subheader('Time-Based Events')
st.line_chart(time_events.set_index('year_month')['incident_count'])


