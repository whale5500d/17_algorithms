# 모노토닉 스택(monotonic stack)
# 스택 안의 값이 항상 한 방향(증가 또는 감소)으로 정렬되도록 유지하는 기법이다.
# 새 원소를 넣기 전에 규칙을 어기는 원소를 먼저 꺼내고, 꺼내지는 순간에 답이 확정되는 문제에 사용된다.
# 첫 문제는 큰 수 찾기로 진행한다.

# 앞에서 푼 문제와 달라지는 지점
# 괄호 검사와 후위 표기식은 '가장 최근 것과 대응'이 목적이었고,
# 스택에 쌓인 원소를 꺼내는 시점이 입력의 종류(닫는 괄호, 연산자)로 정해진다.
# 모노토닉 스택은 꺼내는 시점이 값의 비교로 정해진다.
# 현재 원소가 스택 맨 위보다 크면, 맨 위 원소릐 '다음으로 큰 수'가 현재 원소로 확정되어 꺼낸다.

# 이중 반복문 풀이와의 비교 (모노토닉 스택이 적용되는 문제 유형(use case))
# 각 원소마다 오른쪽을 훑어 처음으로 큰 값을 찾으면 O(N^2)이다.
# 앞에서 푼 슬라이딩 윈도우가 "이전 구간 합을 재사용해 O(N*K)를 O(N)으로 줄인" 것과 같은 방향의 최적화다.
# 이 방식은 각 원소가 스택에 한 번 들어가고 한 번 나오므로, 반복문이 이중으로 보여도 전체가 O(N)이다.
# 모노토닉 스택 없이 풀면 각 원소마다 오른쪽을 끝까지 훑는다.
# [5, 4, 3, 2, 1]처럼 정답이 없는 경우에는 모든 쌍을 비교하므로 O(N^2)이다. N이 10만이면 약 50억 번의 비교가 필요하다.
# "제약 조건 -> 허용 복잡도 역산"에서 N이 10^5 이상이면 O(N^2)은 불가능하고 O(N) 또는 O(N logN)이 필요하다.
# 이 경우에는 모노토닉 스택이 O(N)이 해법이 된다.
# 즉, 이중 반복 시


# 기초 문제 제시
# 정수 리스트 numbers가 주어질 때, 각 원소에 대해 자신보다 오른쪽에 있는 원소 중 처음으로 자신보다 큰 값을 차자 리스트로 반환하라.
# 그런 값이 없으면 -1를 넣는다.

# 직접 정리해볼 5가지
# 스택에 넣는 것
# 꺼내는 조건
# 반복 구조
# 결과 초기화
# 스택의 단조성
def solution(input_list: list[int]) -> list[int]:
    # 결과 리스트 초기화: 모든 칸을 -1로 채움 (다음으로 큰 수가 없는 경우의 값)
    result = [-1] * len(input_list)

    # 스택 초기화: 아직 다음으로 큰 수를 찾지 못한 원소의 인덱스를 담는 리스트
    stack = []

    # 반복문: 인덱스와 값을 함께 순서대로 순회
    for index, value in enumerate(input_list):
        # 반복문: 스택이 비어 있지 않고, 현재 값이 스택 맨 위에 인덱스의 값과 비교해 꺼내는 조건을 만족하는 동안 반복
        while stack and input_list[stack[-1]] < value:
            # 스택에서 맨 위 인덱스를 꺼냄
            top_index = stack.pop()
            # 꺼낸 인덱스의 결과 칸에 현재 값을 기록 (다음으로 큰 수가 확정됨)
            result[top_index] = value

        # 현재 인덱스를 스택에 추가
        stack.append(index)

    # 결과 반환
    return result

input_list = [2, 3, 3, 5]
output_result = [3, 5, 5, -1]
print(solution(input_list))
print(output_result)
# 첫 번째 반복문
#   index = 0, value = 2
#   stack이 비어있으므로, while문을 타지 않음
#   stack.append로 push하여, stack은 [0]

# 두 번째 반복문
#   index = 1, value = 3
#   stack이 비어있지 않고, stack[-1] == 0, input_list[0] == 2이므로, 2 < 3(True)로 while문을 탐.
#       stack.pop() == 0 -> stack은 []이고, top_index == 0 -> result[0] = 3
#       stack이 비었으므로, 더 이상 while문이 돌지 않는다.
#   stack.append로 index를 push하므로, stack은 [1]

# 세 번째 반복문
#   index = 2, value = 3
#   stack이 비어있지 않고, stack[-1] == 1, input_list[1] == 3이므로, 3 < 3(False)로 while문을 타지 않음.
#   stack.append로 index를 push하므로, stack은 [1, 2]

# 네 번째 반복문
#   index = 3, value = 5
#   stack이 비어있지 않고, stack[-1] == 2, input_list[2] == 3이므로, 3 < 5(True)로 while문을 탐.
#       stack.pop() == 2 -> stack은 [1]이고, top_index == 2 -> result[2] = 5
#       stack이 비어있지 않으므로, 한 번 더 돈다.
#       stack.pop() == 1 -> stack은 []이고, top_index == 1 -> result[1] = 5
#       stack이 비었으므로, 더 이상 while문이 돌지 않는다.
#   stack.append로 index를 push하므로, stack은 [3]
# 반복문 종료

# 반복문 종료 이후
# 결과 반환, reuslt = [3, 5, 5, -1]
print("--------------------")

input_list = [9, 1, 5, 3, 6, 2]
output_result = [-1, 5, 6, 6, -1, -1]
print(solution(input_list))
print(output_result)
print("--------------------")

input_list = [1, 2, 3, 4, 5]
output_result = [2, 3, 4, 5, -1]
print(solution(input_list))
print(output_result)
print("--------------------")

input_list = [5, 4, 3, 2, 1]
output_result = [-1, -1, -1, -1, -1] # (감소하는 수열)
print(solution(input_list))
print(output_result)
print("--------------------")

input_list = [7]
output_result = [-1] # (원소 하나)
print(solution(input_list))
print(output_result)
print("--------------------")

input_list = [3, 3, 3]
output_result = [-1, -1, -1] # (같은 값은 "크다"가 아니다)
print(solution(input_list))
print(output_result)
print("--------------------")

input_list = []
output_result = []
print(solution(input_list))
print(output_result)
print("--------------------")