def purify(list_even):
  new_list = []

  for i in range(len(list_even)):
    if list_even[i] % 2 == 0:
      new_list.append(list_even[i])
  return new_list

print(purify([1,2,3]))