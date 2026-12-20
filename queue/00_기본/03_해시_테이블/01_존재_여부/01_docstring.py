# 존재 여부, 중복 검사
# set의 in 연산이 list의 in보다 빠른 이유를 문제의 제약에서 직접 확인한다.

# 문제: 중복 원소 존재 여부
# 정수 리스트 numbers가 주어진다. 어떤 값이 두 번 이상 나타나면 True, 모든 값이 서로 다르면 False를 반환한다.

# 제약
# 0 <= len(numbers) <= 100,000
# 각 원소는 -10^9 이상 10^9 이하의 정수

# 확인할 점
# 각 원소마다 앞에서 나온 값들을 list에서 in으로 검사하면 비교 횟수가 최대 N(N-1)/2이다. N이 100,000일 때 약 50억 번이므로 제약 안에서 시간 초과가 된다. 제약 조건 -> 허용 복잡도 역산을 적용해서, 이 풀이가 어떤 시간 복잡도인지 먼저 계산해본다.
# 풀이 방식은 두 가지가 가능하다. 하나는 순회하면서 본 값을 저장하다가 이미 본 값이 나오면 즉시 반환하는 방식이고, 다른 하나는 원소를 모두 저장한 뒤 개수를 비교하는 방식이다. 두 방식의 시간 복잡도는 같지만, 최선의 경우(중복이 맨 앞에 있을 때)와 추가 메모리 사용에서 차이가 난다.
# 두 방식을 모두 작성해 보고 차이를 설명할 수 있어야 한다.

# 빈 리스트와 원소가 하나인 리스트의 반환값을 확인한다.

def solution_1(input_list: list[int]) -> bool:
    # 방식 1: 순회하면서 이미 본 값을 저장하다가 중복을 발견하면 즉시 반환

    # 이미 본 값을 저장할 자료구조 초기화
    hash = set()

    # 반복문: 리스트의 원소를 순서대로 순회
    for value in input_list:
        # 조건문: 현재 값이 이미 본 값에 있으면
        if value in hash:
            # 중복이 존재하므로 True 반환
            return True

        # 현재 값을 이미 본 값에 추가
        hash.add(value)

    # 반복문 종료 후: 중복이 없으므로 False 반환
    return False

def solution_2(input_list: list[int]) -> bool:
    # 방식 2: 원소를 모두 저장한 뒤 개수를 비교

    # 원소를 모두 저장한 자료구조 생성 (중복은 하나로 합쳐짐)
    unique_values = set(input_list)

    # 저장한 자료구조의 길이와 원래 리스트의 길이가 다르면 중복이 존재함.
    # 비교 결과를 반환
    return len(unique_values) != len(input_list)

input_list = [1, 2, 3, 1]
output_result = True
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print('--------------------')

input_list = [1, 2, 3, 4]
output_result = False
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print('--------------------')

input_list = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]
output_result = True
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print('--------------------')

input_list = [-1, -1]
output_result = True
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print('--------------------')

input_list = [7]
output_result = False
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print('--------------------')

input_list = []
output_result = False
print(solution_1(input_list))
print(solution_2(input_list))
print(output_result)
print('--------------------')

import time

def solution_list(input_list: list[int]) -> bool:
    # 비교용: 이미 본 값을 list에 저장 (in 연산이 O(N)이라 전체 O(N^2))
    seen_values = []

    for value in input_list:
        if value in seen_values:
            return True
        seen_values.append(value)

    return False

def measure_seconds(function, input_list: list[int], repeat_count: int = 5) -> float:
    best_seconds = float("inf")
    for _ in range(repeat_count):
        start = time.perf_counter()
        function(input_list)
        elapsed_seconds = time.perf_counter() - start
        best_seconds = min(best_seconds, elapsed_seconds)
    return best_seconds


def report(function, sizes: list[int]) -> None:
    previous = None
    for size in sizes:
        input_list = list(range(size))
        seconds = measure_seconds(function, input_list)
        ratio = "-" if previous is None else f"{seconds / previous:.2f}x"
        print(f"{function.__name__:14} N={size:>9,} {seconds:10.5f}s ratio={ratio}")
        previous = seconds


report(solution_list, [5_000, 10_000, 20_000])
report(solution_1, [500_000, 1_000_000, 2_000_000])
report(solution_2, [500_000, 1_000_000, 2_000_000])