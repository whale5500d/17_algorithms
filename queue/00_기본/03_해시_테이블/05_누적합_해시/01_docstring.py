# 누적합 + 해시
# 앞에서 푼 보완값 탐색의 "앞에서 이미 나온 값을 조회한다"는 구조에, 누적합을 결합한다.
# 이 유형은 해시 테이블 유형 중 난이도가 가장 높다.

# 문제: 합이 target인 연속 부분 배열의 개수
# 정수 리스트 numbers와 정수 target_sum이 주어진다.
# 연속한 원소로 이루어진 부분 배열 중 합이 target_sum인 것의 개수를 반환한다.
# 부분 배열은 시작 위치와 끝 위치로 구분하며, 원소가 같아도 위치가 다르면 서로 다른 부분 배열이다.

# 제약
# 1 <= len(numbers) <= 100,000
# 각 원소는 -1,000 이상 1,000 이하의 정수. 음수와 0이 포함될 수 있다.
# -10^7 <= target_sum <= 10^7

def solution_by_brute_force(numbers: list[int], target_sum: int) -> int:
    # 방식 1: 이중 반복문으로 모든 부분 배열의 합을 확인

    # 합이 target_sum인 부분 배열의 개수를 저장할 변수 초기화
    count = 0

    # 반복문: 부분 배열의 시작 위치를 순회
    print(f"numbers: {numbers}, target_sum: {target_sum}")
    for start in range(len(numbers)):
        # 현재 시작 위치에서 시작하는 부분 배열의 합을 누적할 변수 초기화
        running_sum = 0

        # 반복문: 부분 배열의 끝 위치를 시작 위치부터 끝까지 순회
        for end in range(start, len(numbers)):
            # 끝 위치의 원소를 합에 더함
            running_sum += numbers[end]

            # 조건문: 합이 target_sum과 같으면
            if running_sum == target_sum:
                # 개수를 1 증가
                count += 1

    # 개수 반환
    return count

# 이해 안됨.
def solution_by_prefix_sum(numbers: list[int], target_sum: int) -> int:
    # 방식 2: 누적합과 dict를 결합하여 한 번의 순회로 개수를 계산

    # 합이 target_sum인 부분 배열의 개수를 저장할 변수 초기화
    count = 0
    # 0
    # 1(0+1)
    # 2(0+1+1)

    # 현재까지의 누적합을 저장할 변수 초기화
    prefix_sum = 0
    # 1
    # 3(1+2)
    # 6(1+2+3)

    # 누적합의 등장 횟수를 저장할 dict 초기화 (key: 누적합, value: 그 누적합이 앞에서 나온 횟수)
    # 초기값이 필요한지 판단 (원소가 첫 위치부터 시작하는 부분 배열의 처리 방식)
    count_by_prefix_sum = {0: 1}
    # {0: 1, 1: 1}
    # {0: 1, 1: 1, 3: 1}
    # {0: 1, 1: 1, 3: 1, 6: 1}

    # 반복문: 원소를 순서대로 순회
    # [1, 2, 3]
    for value in numbers:
        # 현재 원소를 누적합에 더함
        prefix_sum += value
        # 1
        # 3 (=1+2)
        # 6 (=1+2+3)

        # 현재 누적합에서 target_sum을 뺀 값이 앞에서 몇 번 나왔는지 조회하여 개수에 더함
        key = prefix_sum - target_sum
        # -2 (=1-3)
        # 0 (=3-3)
        # 3 (=6-3)

        value = count_by_prefix_sum.get(key, 0)
        # 0 (count_by_prefix_sum[-2]는 없으므로 default인 0을 반환)
        # 1 (count_by_prefix_sum[0]은 1이므로)
        # 1 (count_by_prefix_sum[3]은 1이므로)

        count += value
        # 0 (= 0 + 0)
        # 1 (= 0 + 0 + 1)
        # 2 (= 0 + 0 + 1 + 1)

        # 현재 누적합의 등장 횟수를 1 증가 (조회와 저장의 순서 주의)
        prefix_value = count_by_prefix_sum.get(prefix_sum, 0)
        # 0 (count_by_prefix_sum.get(1)는 없으므로, default인 0을 반환)
        # 0 (count_by_prefix_sum.get(3)는 없으므로, default인 0을 반환)
        # 0 (count_by_prefix_sum.get(6)는 없으므로, default인 0을 반환)

        count_by_prefix_sum[prefix_sum] = prefix_value + 1
        # 1 (= 0 + 1), count_by_prefix_sum: {0:1, 1:1}
        # 1 (= 0 + 1), count_by_prefix_sum: {0:1, 1:1, 3:1}
        # 1 (= 0 + 1), count_by_prefix_sum: {0:1, 1:1, 3:1, 6:1}


    # 개수 반환
    return count

input_list = [1, 1, 1]
target_sum = 2
output_result = 2
print(solution_by_brute_force(input_list, target_sum))
print(solution_by_prefix_sum(input_list, target_sum))
print(output_result)
print("-----------------------")

input_list = [1, 2, 3]
target_sum = 3
output_result = 2
print(solution_by_brute_force(input_list, target_sum))
print(solution_by_prefix_sum(input_list, target_sum))
print(output_result)
print("-----------------------")

input_list = [1, 2, 1, 2, 1]
target_sum = 3
output_result = 4
print(solution_by_brute_force(input_list, target_sum))
print(solution_by_prefix_sum(input_list, target_sum))
print(output_result)
print("-----------------------")

input_list = [1, -1, 0]
target_sum = 0
output_result = 3
print(solution_by_brute_force(input_list, target_sum))
print(solution_by_prefix_sum(input_list, target_sum))
print(output_result)
print("-----------------------")

input_list = [-1, -1, 1]
target_sum = 0
output_result = 1
print(solution_by_brute_force(input_list, target_sum))
print(solution_by_prefix_sum(input_list, target_sum))
print(output_result)
print("-----------------------")

input_list = [0, 0, 0]
target_sum = 0
output_result = 6
print(solution_by_brute_force(input_list, target_sum))
print(solution_by_prefix_sum(input_list, target_sum))
print(output_result)
print("-----------------------")

input_list = [3]
target_sum = 3
output_result = 1
print(solution_by_brute_force(input_list, target_sum))
print(solution_by_prefix_sum(input_list, target_sum))
print(output_result)
print("-----------------------")

input_list = [3]
target_sum = 5
output_result = 0
print(solution_by_brute_force(input_list, target_sum))
print(solution_by_prefix_sum(input_list, target_sum))
print(output_result)
print("-----------------------")