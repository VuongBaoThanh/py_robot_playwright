def chuoidoixung(x: int) -> bool:
    string_x = str(x)
    if string_x == string_x[::-1]:
        return True
    return False

def chuoidoixungLoop(x:int) -> bool:
    string_x = str(x)
    left = 0
    right = len(string_x) - 1
    while left < right:
        if string_x[left] != string_x[right]:
            return False
        left += 1
        right -= 1
    return True

##Input: nums = [2,7,11,15], target = 9
# Output: [0,1]
# Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
def twoSum(nums: list[int], target: int) -> list[int]:
    for x in range(len(nums)):
        for y in range(x + 1, len(nums)):
            if nums[x] + nums[y] == target:
                return [x, y]

##('I', 'V', 'X', 'L', 'C', 'D', 'M') 
## I=1,V =5, X=10, L=50, C=100, D=500, M=1000
##Input: s = "LVIII", Output: 58 >> L > V > I = I = I 
##Input: s = "IV", Output: 4 >> I < V
def kytulama_exp(s: str) -> int:
    chars = {'I': 1, 'V': 5, 'X': 10, 'L':50, 'C':100, 'D': 500, 'M': 1000}
    total = 0 
    nums = len(s)
    for i in range(nums):
        current_char  = s[i]                #I, V
        current_value = chars[current_char] #1, 5
        if i + 1 < nums:
            next_char = s[i + 1]
            next_value = chars[next_char]
            if next_value > current_value:
                total -= current_value
            else:
                total += current_value
        else:
            total += current_value

    return total

def kytulama(s: str) -> int:
    chars = {'I': 1, 'V': 5, 'X': 10, 'L':50, 'C':100, 'D': 500, 'M': 1000}
    total = 0 
    nums = len(s)
    for i in range(nums):
        current = chars[s[i]]
        # nextV = 
        if (i+1) < nums and current < chars[s[i+1]]:
            total -= current
        else:
            total +=current

    return total
# nums = [2, 5, 8, 1, 9]	>> expected: [25, 1, 81]
def musole(nums: list) -> list:
    result = []
    for i in nums:
        if i % 2 != 0:
            result.append(i**2)
    return result

## mylist = ['a', 'b', 'a', 'c', 'b', 'a'] >> output: {'a': 3, 'b': 2, 'c': 1}
def count_chars(array: list) -> dict:
    output = {}
    for i in array:
        if i not in output:
            output[i] = 1
        else:
            output[i] +=1
    return output

## this_dict = {'a': 3, 'b': 2, 'c': 1} >> expected: ['a', 'b', 'c']
def get_keys(my_dict: dict):
    output = []
    for x in my_dict.keys():
        if x not in output:
            output.append(x)
    return output


## Input: strs = ["flower","flow","flight"] >> Output: "fl"
## Input: strs = ["dog","racecar","car"] >> Output: ""
def longestCommonPrefix(strs: list[str]) -> str:
    first = strs[0]
    for i in range(len(first)):
        for word in strs:
            if word[i] != first[i]:
                return first[0:i]
            if i >= len(word):
                return first[0:i]
    return first ## run with strs = ["flower", "flower", "flower"] or strs = ["flower"]
            

def main():
    print(longestCommonPrefix(["flower","flow","flight"]))
    # print(get_keys({'a': 3, 'b': 2, 'c': 1}))

if __name__ == '__main__':
    main()