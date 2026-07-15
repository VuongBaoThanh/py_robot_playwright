def group_anagrams():
    data = ["eat","tea","tan","ate","nat","bat"]
    # [["eat","tea","ate"],["tan","nat"],["bat"]]
    # result = "".join(data)
    group = {}
    for item in data:
        sortItem = sorted(item)
        key = "".join(sortItem)
        
        if key not in group:
            group[key] = []
        group[key].append(item)
        
    return list(group.values())

def count_group_anagrams():
    strs = ["eat","tea","tan","ate","nat","bat"]
    result = {}

    for word in strs:
        count = [0] * 26  # a → z

        for c in word:
            count[ord(c) - ord('a')] += 1

        key = tuple(count)  # 🔥 hashable

        if key not in result:
            result[key] = []

        result[key].append(word)

    return list(result.values())

def count_characters(data):
    # Input: "aabbbcccc"
    # Output: {"a":2,"b":3,"c":4}
    group = {}
    for x in data:
        ## case 1
        # if x not in group:
        #     group[x] = 1
        # else:
        #     group[x] += 1
        ## case 2:
        group[x] = group.get(x, 0) + 1
    return group

def merge_2_dict(list1, list2):
    # users = [{"id":1,"name":"Anna"}, {"id":2,"name":"John"}]
    # scores = [{"id":1,"score":8}, {"id":2,"score":7}]
    # >> [{"id":1,"name":"Anna","score":8}, {"id":2,"name":"John","score":7}]
    result = []
    for x in list1:
        for y in list2:
            if y["id"] == x["id"]:
                merge = {}
                merge["id"] = y["id"]
                merge["name"] = x["name"]
                merge["score"] = y["score"]
                result.append(merge)

    return result

def group_anagrams1(strs):
    # data = ["eat","tea","tan","ate","nat","bat"]
    # [["eat","tea","ate"],["tan","nat"],["bat"]]
    result = {}

    for word in strs:
        # TODO: tạo key từ word
        key = "".join(sorted(word))

        if key not in result:
            result[key] = []

        result[key].append(word)

    return list(result.values())

def merge(list1, list2):
    group = []

    # 🔥 build map trước
    score_map = {}
    for y in list2:
        score_map[y["id"]] = y["score"]
    print(score_map)

    # 🔥 chỉ loop 1 lần
    for x in list1:
        merge = {}
        merge["id"] = x["id"]
        merge["name"] = x["name"]

        if x["id"] in score_map:
            merge["score"] = score_map[x["id"]]

        group.append(merge)

    return group

def remove_0(data: list):
    # Array [5,4,8,0,3,6] >> Expected [5,4,8,3,6]
    ## case1
    # result = []
    # for x in data:
    #     if x != 0:
    #         result.append(x)
    # return result 
    ## case2
    # for x in data:
    #     if x == 0:
    #         data.remove(x)
    # return data
    result = [x for x in data if x != 0]
    return result

def remove_duplicate(data: list):
    ## data = [3, 1, 3, 2, 1, 4, 2] ## expected [3, 1, 2, 4]
    result = []
    for i in data:
        if i not in result:
            result.append(i)
    result = sorted(result, reverse=True)
    return result

def x_mu_2(data: list):
    ## nums = [1, 2, 3, 4]	#expected nums = [1, 4, 9, 16]
    result = []
    for i in data:
        ## i*i = i**2
        result.append(i**2)
    return result

def main():
    data = [1, 2, 3, 4]
    print(x_mu_2(data))

if __name__ == '__main__':
    main()