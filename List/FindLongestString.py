def find_longest_string(string_list):
    longest = ""
    max_length = 0
    for ele in string_list:
        if len(ele)>max_length:
            max_length = len(ele)
            longest = ele
    return longest
        
        
    
    


string_list = ['apple', 'banana', 'kiwi', 'pear']
longest = find_longest_string(string_list)
print(longest)  


"""
    EXPECTED OUTPUT:
    ----------------
    banana
    
"""