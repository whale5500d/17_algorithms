# 보완값 (complement) 탐색
# 이중 반복문을 순회 한 번과 해시 조회로 바꾸는 과정을 직접 확인한다.

# 문제: 합이 target인 두 원소의 인덱스
# 정수 리스트 numbers와 정수 target이 주어진다. 서로 다른 두 위치 i, j(i < j)의 원소 합이 target이 되는 [i, j]를 반환한다.
# 정답은 정확히 하나만 존재한다고 보장한다.
# 같은 위치의 원소를 두 번 사용할 수 없지만, 값이 같은 서로 다른 두 원소는 사용할 수 있다.

# 제약
# 2 ≤ len(numbers) ≤ 100,000.
# 각 원소는 -10^9 이상 10^9 이하의 정수.
# -2 × 10^9 ≤ target ≤ 2 × 10^9.

def solution(numbers: list[int], target: int) -> list[int]:
    # 이미 본 값을 저장할 dict 초기화 (key: 값, value: 그 값의 인덱스)
    index_by_value = {}

    # 반복문: 인덱스와 값을 함께 순서대로 순회
    for index, value in enumerate(numbers):
        # 현재 값과 짝이 되어 합이 target이 되는 보완값 계산
        complement = target - value

        # 조건문: 보완값이 이미 본 값에 있으면
        if complement in index_by_value:
            # 보완값의 인덱스와 현재 인덱스를 [i, j] 형태(i < j)로 반환
            return [index_by_value[complement], index]

        # 현재 값과 인덱스를 이미 본 값에 저장
        index_by_value[value] = index

    # 정답이 반드시 존재하므로 여기에 도달하지 않지만, 반환 타입을 맞추기 위한 값
    return []

numbers = [2, 7, 11, 15]
target = 9
output_result = [0, 1] # 2 + 7.
print(solution(numbers, target))
print(output_result)
print("-----------------------------")

numbers = [3, 2, 4]
target = 6
output_result = [1, 2] # 3 + 3은 같은 위치를 두 번 쓰므로 불가능하고, 2 + 4가 정답.
print(solution(numbers, target))
print(output_result)
print("-----------------------------")

numbers = [3, 3]
target = 6
output_result = [0, 1] # 값이 같은 서로 다른 두 원소.
print(solution(numbers, target))
print(output_result)
print("-----------------------------")

numbers = [-1, -2, -3, -4, -5]
target = -8
output_result = [2, 4] # -3 + -5.
print(solution(numbers, target))
print(output_result)
print("-----------------------------")

numbers = [0, 4, 3, 0]
target = 0
output_result = [0, 3] # 0 + 0.
print(solution(numbers, target))
print(output_result)
print("-----------------------------")

# 확인할 점
# 모든 쌍을 비교하는 이중 반복문은 비교 횟수가 N(N-1)/2이다. N이 100,000일 때 약 50억 번이다. 앞에서 측정한 list 버전의 O(N²) 결과와 같은 계열이므로, 제약 조건 → 허용 복잡도 역산을 먼저 적용해서 이 풀이의 한계를 계산해 본다.
# 순회 한 번으로 풀려면 현재 값 value에 대해 필요한 값(target - value, 보완값)이 앞에서 이미 나왔는지 조회해야 한다. 어떤 값을 key로, 무엇을 value로 저장할지 설계한다. 정답에 필요한 정보가 값이 아닌 인덱스라는 점에 주의한다.
# 조회와 저장의 순서에 따라 결과가 달라진다. [3, 2, 4], 6에서 현재 값을 저장한 뒤에 조회하면 어떤 오답이 나오는지 직접 추적해서 올바른 순서를 정한다.
# [3, 3], 6처럼 같은 값이 둘 이상 있을 때 dict에 같은 key를 저장하면 어떻게 되는지 확인한다.
# 반환하는 [i, j]에서 i < j가 되도록 두 인덱스의 순서를 확인한다.