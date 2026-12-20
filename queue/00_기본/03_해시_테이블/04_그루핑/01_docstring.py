# 그루핑(key 설계)
# 같은 그룹이 같은 key가 되도록 key를 설계하는 것이 햄심
# 보완값 탐색과 달리 dict의 value가 리스트라는 점이 다르다.

# 문제: 애너그램 그룹 묶기
# 문자열 리스트 words가 주어진다. 문자를 재배열해서 서로 같아지는 단어(애너그램)끼리 묶어 리스트의 리스트로 반환한다.
# 반환 순서는 다음 규칙을 따른다.
# - 한 그룹 안의 단어는 입력에 나온 순서를 유지한다.
# - 그룹의 순서는 각 그룹의 첫 단어가 입력에서 처음 나온 순서를 따른다.

# 제약
# 0 <= len(words) <= 10,000
# 각 단어의 길이는 0 이상 100 이하이며, 영어 소문자로만 구성
# 빈 문자열("")도 하나의 단어로 취급한다.

# 확인할 점
# 핵심은 key 설계다. 다음 두 가지 방식으로 작성한다.
# 방식 1: 단어의 문자를 정렬한 문자열을 key로 사용한다.
# 방식 2: 알파벳 26개 각각의 등장 횟수를 나열한 tuple을 key로 사용한다.
# key는 해시 가능(hashable)해야 한다. 앞에서 정리한 핵심 조건 1번에 따라 list는 key로 쓸 수 없으므로, 방식 1에서 sorted()의 결과(리스트)를 어떻게 key로 만들지 정해야 한다.
# 두 방식의 시간 복잡도를 단어 하나의 길이 L과 단어 수 N으로 표현해서 비교한다. 방식 1은 정렬 비용, 방식 2는 26칸 tuple 생성 비용이 L에 어떻게 의존하는지 계산한다.
# value가 리스트인 dict에 원소를 추가하는 방법은 두 가지가 있다. dict.get(key, default)으로 읽는 방식과 collections.defaultdict(list)를 쓰는 방식이다. 앞에서 정리한 defaultdict의 조회만 해도 key가 생성되는 성질이 이 문제에서 문제가 되는지 확인한다.
# 반환 순서 규칙은 dict의 삽입 순서 유지 성질에 의존한다. 이 성질이 반환값의 어느 부분을 보장하는지 설명할 수 있어야 한다.
# 빈 문자열과 빈 리스트의 반환값을 확인한다.
import collections
def solution_1(input_list: list[str]) -> list[list[str]]:
    # 방식 1: 정렬한 문자열을 key로 사용

    # 그룹을 저장할 dict 초기화 (key: 정렬한 문자열, value: 그 key에 해당하는 단어 리스트)
    words_by_key = {}
    ## 방법 3: collections.defaultdict(...) 사용 방법
    # words_by_key = collections.defaultdict(list)

    # 반복문: 단어를 입력 순서대로 순회
    for word in input_list:
        # 단어의 문자를 정렬하고, 해시 가능한 타입(문자열)으로 변환해 key 생성
        sorted_word = sorted(word)
        # key = sorted_word
        key = "".join(sorted_word)
    
        # key에 해당하는 리스트에 현재 단어를 추가 (key가 처음 등장하면 빈 리스트부터 시작)
        ## 방법 1
        word_list = words_by_key.get(key, [])
        word_list.append(word)
        words_by_key[key] = word_list

        ## 방법 2
        # words_by_key.setdefault(key, []).append(word)

        ## 방법 3: collections.defaultdict(...) 사용 방법
        # words_by_key[key].append(word)

    # dict의 value들을 리스트로 변환하여 반환 (dict의 삽입 순서가 그룹 순서가 됨)
    return list(words_by_key.values())

def solution_2(input_list: list[str]) -> list[list[str]]:
    # 방식 2: 알파벳 26개의 등장 횟수 tuple을 key로 사용

    # 그룹을 저장할 dict 초기화 (key: 26칸 횟수 tuple, value: 그 key에 해당하는 단어 리스트)
    words_by_key = {}

    # 반복문: 단어를 입력 순서대로 순회
    for word in input_list:
        # 알파벳 26칸을 0으로 채운 횟수 리스트 초기화
        count_list = [0] * 26

        # 반복문: 단어의 문자를 순회
        for char in word:
            # 문자의 알파벳 순번(a는 0, b는 1, ...)을 계산해 해당 칸의 횟수를 1 증가
            alphabet_index = ord(char) - ord('a') # 유니 코드
            count_list[alphabet_index] += 1

        # 횟수 리스트를 해시 가능한 타입(tuple)으로 변환해 key 생성
        key = tuple(count_list)

        # key에 해당하는 리스트에 현재 단어를 추가 (key가 처음 등장하면 빈 리스트부터 시작)
        word_list = words_by_key.get(key, [])
        word_list.append(word)
        words_by_key[key] = word_list

    # dict의 value들을 리스트로 변환하여 반환
    return list(words_by_key.values())

input_list = ["eat", "tea", "tan", "ate", "nat", "bat"]	
output_result = [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print("-------------------------")

input_list = ["listen", "silent", "enlist", "google", "gogole"]	
output_result = [["listen", "silent", "enlist"], ["google", "gogole"]]
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print("-------------------------")

input_list = ["ab", "ba", "abc", "cab", "bca", "c"]	
output_result = [["ab", "ba"], ["abc", "cab", "bca"], ["c"]]
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print("-------------------------")

input_list = [""]	
output_result = [[""]]
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print("-------------------------")

input_list = ["a"]	
output_result = [["a"]]
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print("-------------------------")

input_list = []	
output_result = []
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print("-------------------------")