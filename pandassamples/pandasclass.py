#IMPORTAR ARCHIVOS CSV
import pandas as pd

print('-------------IMPORTING CSV FILES-------------')

movies=pd.read_csv('movies.csv')
#print(movies.head(3))
print('')
print(movies.columns)

print(movies.shape)

print('-------------IMPORTING CSV FILES-------------')

ratings=pd.read_csv('ratings.csv')
#print(movies.head(3))
print('')
print(ratings.columns)

print(ratings.shape)
print(ratings.shape)



print('-------------IMPORTING CSV FILES-------------')

tags=pd.read_csv('tags.csv')
#print(movies.head(3))
print('')
print(tags.columns)

print(tags.shape)
print(tags.tail(3))
del ratings['timestamp']
del tags['timestamp']
print(ratings.columns)
print(tags.columns)
print('variables timestamp eliminadas')
print()
print(tags.iloc[0])

print(tags.iloc[[0, 22, 500]])
print(tags.index)
print("-------------RATINGS-----------------")
print(ratings.head(5))


print(ratings['rating'].describe())
print(ratings['rating'].mean())
print(ratings['rating'].min())
print(ratings['rating'].max())


is_highly_rated = ratings['rating'] >= 4
print(ratings[is_highly_rated].head(4))
print(ratings.shape)
print(ratings[is_highly_rated].shape)
print(movies.columns)
print(movies.head(2))

is_animation=movies['genres'].str.contains('Animation')
print(movies.shape)
print(movies[is_animation].shape)


print('movies')
print(movies.columns)
print('ratings')
print(ratings.columns)


