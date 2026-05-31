ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello": "titi!"}

# A list is changeable: replace the item at position 1 (the second item).
ft_list[1] = "World!"

# A tuple is frozen, so we build a NEW tuple and reassign it.
# We keep the first item by reading ft_tuple[0].
ft_tuple = (ft_tuple[0], "UAE!")

# A set has no positions, so remove the old value and add the new one.
ft_set.remove("tutu!")
ft_set.add("Abu Dhabi!")

# A dict is changed by its key. The key here is "Hello".
ft_dict["Hello"] = "42AbuDhabi!"

print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)
