# class solution:
#     def twosum(self, nums, target):
#         num_map = {}
#         for i, num in enumerate(nums):
#             complement = target - num
#             if complement in num_map:
#                 return [num_map[complement], i]
#             num_map[num] = i
    
    # sql part(combine two tables)
    
    # select  p.lastName , p.firstName , a.city , a.state 
    # from person p left join address a 
    # on p.personId=a.personId;