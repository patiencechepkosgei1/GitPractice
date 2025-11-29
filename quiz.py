inventory = { "Warehouse1": { "Electronics": {"Laptops": 50, "Phones": 120, "Cameras": 35}, "Furniture": {"Desks": 20, "Chairs": 40} },
             "Warehouse2": { "Electronics": {"Laptops": 30, "Phones": 80}, "Appliances": {"Toasters": 15, "Blenders": 25} } }
print(inventory)

total_stock_perwarehouse = {}
for warehouse,categories in inventory.items():
    total_stock = 0
    for items in categories.values():
        total_stock += sum(items.values())
    total_stock_perwarehouse[warehouse] = total_stock  
print(total_stock_perwarehouse)



total_stock_percategory = {}
for category in ["Electronics", "Furniture", "Appliances"]:
    total_stock = 0
    for warehouse, categories in inventory.items():
        if category in categories:
            total_stock += sum(categories[category].values())
    total_stock_percategory[category] = total_stock

print("Total stock per category:", total_stock_percategory)



movies = { 
    "Inception": {
         "year": 2010,
         "ratings": [5, 4, 5, 5, 3],
         "cast": ["Leonardo DiCaprio", "Joseph Gordon-Levitt"] }, 
     "Interstellar": {
          "year": 2014, 
          "ratings": [4, 5, 5, 4], 
          "cast": ["Matthew McConaughey", "Anne Hathaway"] },
     "Tenet": {
          "year": 2020, 
          "ratings": [], 
          "cast": ["John David Washington", "Robert Pattinson"] } }

average_rating = {}
for movie,details in movies.items():
    rating = details['ratings']
    if rating:
        avg = sum(rating)/len(rating)
    else:
        avg = 0
    average_rating[movie] = avg
print("Average Ratings:", average_rating)


highest_rated_movie= {}


data = [9,2,3,4,10,23,14,5]
even_numbers = [num for num in data if num % 2 == 0]
print('evene numbers :', even_numbers )

squared_numbers = [num** 2 for num in data if num % 2 == 0]
print ('squared even numbers :', squared_numbers)


odd_numbers = [num for num in data if num % 2 != 0]
print('odd numbers :', odd_numbers )

odd_numbers2 = [ num if num % 2 != 0 else 0 for num in data ]
print('odd numbers with 0 in place of even numbers :', odd_numbers2 )



data2 = [3,20,2,35,76,20,15,60,8]

divisible_by_5 = [ num for num in data2 if num % 5 ==0]
print('numbers divisible by 5 :', divisible_by_5 )
# if divisible by 5 add 20 to the number else keep the number as is
divisible_by_5_added20 = [ num + 20 if num % 5 ==0 else num for num in data2 ]
print('numbers divisible by 5 with added 20 :', divisible_by_5_added20 )

#return a list of numbers greater than 30 divided by 3
devided_by_3 = [ num / 3 for num in data2 if num > 30 ]
print('numbers greater than 30 divided by 3 :', devided_by_3 )

devided_by_3greaterthan30 = [num / 3 if num > 30 else num for num in data2]
print('numbers greater than 30 divided by 3 else the number itself :', devided_by_3greaterthan30 )  


names,ages = ['Ivy', 'George', ' Brian'], [16, 20, 25]
name_dict= zip(names,ages)



len_greater5 = {name:age + 5 if len(name)> 5 else age for name,age in name_dict}
print(len_greater5)
# append 'ab' to names with length less than 5
names,ages = ['Ivy', 'George', ' Brian'], [16, 20, 25]
name_dict= zip(names,ages)
name_less5 = {name + 'ab' if len(name) < 5 else name: age for name,age in name_dict}
print(name_less5)


