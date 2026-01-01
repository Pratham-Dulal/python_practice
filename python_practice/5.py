# 5. Generate a frequency table for the ratings list which is initialized below.
ratings = ['4+', '9+', '12+', '17+', '4+', '12+', '4+', '9+', '17+', '12+', '4+', '17+']
#     a.	Start by creating an empty dictionary named content_ratings
#     b.	Loop through the ratings list. For each iteration, complete the following:
#         If the rating is already in content_ratings then increment the frequency of that rating by 1.
#         Else, initialize the rating with a value of 1 inside the content_ratings dictionary.
current_rating={}
while ratings:
    rating=ratings.pop()
    current_rating[rating]=current_rating.get(rating,0) +1
print(current_rating)
