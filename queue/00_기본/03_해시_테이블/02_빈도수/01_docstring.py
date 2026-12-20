# 빈도수 계산
# key별 횟수를 누적하는 dict 패턴을 익히고, 값 범위가 큰 경우에 배열 카운팅 대신 해시 테이블이 필요한 이유를 확인한다.

# 문제: 최빈값 찾기
# 정수 리스트 numbers가 주어진다. 가장 많이 등장한 값을 반환한다. 등장 횟수가 같은 값이 여러 개면 그중 가장 작은 값을 반환한다. 리스트가 비어 있으면 -1을 반환한다.

# 제약
# 0 <= len(numbers) <= 100,000
# 각 원소는 -10^9 이상 10^9 이하의 정수

def solution_1(input_list: list[int]) -> int:
    # 방식 1: dict에 key별 등징 횟수를 직접 누적

    # 등장 횟수를 저장할 dict 초기화 (key: 값, value: 등장 횟수)
    count_by_value = {}

    # 반복문: 리스트의 원소를 순서대로 순회
    for value in input_list:
        # dict에서 현재 값의 횟수를 읽고(get, 없으면 기본값 0) 1을 더해 갱신
        count_by_value[value] = count_by_value.get(value, 0) + 1

    # 최빈값 후보 초기화: 가장 많이 등장한 값과 그 횟수를 저장할 변수 준비
    # 빈 리스트일 때 반환할 -1을 고려해 초기값을 정함
    best_value = -1
    best_count = 0
    
    # 반복문: dict의 (값, 횟수) 쌍을 순회
    for value, count in count_by_value.items():
        # 조건문: 횟수가 현재 최다 횟수보다 크면
        if count > best_count:
            # 후보 값과 후보 횟수를 현재 쌍으로 갱신
            best_value = value
            best_count = count
        # 조건문: 횟수가 최다 횟수와 같고, 값이 후보 값보다 작으면
        elif count == best_count and value < best_value:
            # 후보 값을 현재 값으로 갱신
            best_value = value

    # 최빈값 반환
    return best_value

from collections import Counter
def solution_2(input_list: list[int]) -> int:
    # 방식 2: collections.Counter로 등장 횟수 계산

    # Counter로 등장 횟수 계산
    count_by_value = Counter(input_list)

    # 조건문: 리스트가 비어 있으면 -1 반환
    if not count_by_value:
        return -1

    # 최다 등장 횟수 구하기 (Counter의 values 중 최댓값)
    max_count = max(count_by_value.values())

    # 최다 등장 횟수와 같은 횟수를 가진 값들 중 가장 작은 값 구하기
    candidate_values = [value for value, count in count_by_value.items() if count == max_count]

    # 결과 반환
    return min(candidate_values)

input_list = [1, 2, 2, 3, 3]
output_result = 2 # 2와 3이 두 번씩, 더 작은 값 2.
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print('----------------------')

input_list = [7, 7, 8, 8, 8, 7]
output_result = 7 # 7과 8이 세 번씩, 더 작은 값 7.
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print('----------------------')

input_list = [4, 4, 4, 1, 1]
output_result = 4 # 4가 세 번으로 최다.
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print('----------------------')

input_list = [-1, -1, 2, 2, -3]
output_result = -1 # -1과 2가 두 번씩, 더 작은 값 -1.
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print('----------------------')

input_list = [5]
output_result = 5 # 원소가 하나.
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print('----------------------')

input_list = []
output_result = -1 # 빈 리스트.
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print('----------------------')

# 확인할 점
# 횟수 누적은 두 가지 방식으로 작성해본다. 하나는 dict에서 get(key, 기본값)으로 읽고 갱신하는 방식이고, 다른 하나는 collections.Counter를 사용하는 방식이다. dict의 없는 key 접근 시 KeyError가 발생하는 조건을 직접 확인한다.
# 동률 처리 기준을 정해야 한다. 횟수가 더 크면 갱신하고, 횟수가 같으면 값을 더 작을 때 갱신하는 조건을 어떻게 쓸지 설계한다. Counter.most_common()은 동률일 때 먼저 등장한 key를 앞에 두므로, 이 문제의 "가장 작은 값" 조건과 일치하지 않는다는 점에 주의한다.
# 값의 범위가 -10^9이므로, 앞에서 정리한 표 3(해시 테이블이 아닌 도구와의 구분)의 "key가 작은 정수 범위면 배열 카운팅"을 이 문제에 쓸ㄷ 수 없다. 배열 카운팅을 적용하려면 몇 칸의 배열이 필요한지 계산해서 이유를 설명할 수 있어야 한다.
# 빈 리스트이 반환값을 확인한다.