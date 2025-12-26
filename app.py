import streamlit as st
import pickle
import pandas as pd

#title
st.title('Movies Recommender')


#creating movies list dropdown
movies_list1= pickle.load(open('/Users/harshwardhanmourya/Desktop/dev/python/movie recommendation/movies.pkl','rb'))

# movies_list= movies_list['title']

Selected_movie= st.selectbox('Select a Movie: ', movies_list1['title'].values)

#adding button and recommendation list

similarity= pickle.load(open('/Users/harshwardhanmourya/Desktop/dev/python/movie recommendation/similarity.pkl','rb'))
def recommand(movie):
    movie_index= movies_list1[movies_list1['title']== movie].index[0]
    movie_list= sorted(list(enumerate(similarity[movie_index])),reverse=True, key= lambda x:x[1])[1:11]

    recommanded_list=[]

    for i in movie_list:
        recommanded_list.append(movies_list1.iloc[i[0]].title)
    return recommanded_list


if st.button('Recommend'):
    recommendation = recommand(Selected_movie)
    for i in recommendation:
        st.write(i)



# streamlit run ./movie\ recommendation/app.py