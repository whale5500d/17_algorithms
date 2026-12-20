# 큐 시뮬레이션(queue simulation)
# 규칙에 따라 큐의 앞에서 원소를 꺼내 처리하고, 조건에 따라 뒤에 다시 넣는 과정을 반복하는 유형
# collections.deque의 popleft() (O(1))를 쓰고, list.pop(0) (O(N))은 사용하지 않는다.

# 적용 신호
# | 신호 | 문제 문장의 표현 예시 |
# | --- | --- |
# | 원형 구조 | "원을 이루어 앉아", "마지막 다음은 다시 처음" |
# | 앞에서 꺼내 뒤로 보냄 | 맨 앞 원소를 뒤로 보낸다, 대기열 |
# | 선입선출 처리 순서 | 먼저 온 순서대로 처리 |

# 문제: 요세푸스 순열(Josephus permutation)
# 1번부터 N번까지 N명이 원을 이루어 앉아 있다. 1번부터 시작해 K번째 사람을 제거하고, 제거된 다음 사람부터 다시 세어 K번째 사람을 제거한다. 모두 제거될 때까지 반복한다. 제거되는 사람의 번호를 순서대로 담은 리스트를 반환한다.

# 제약: 1 <= K <= N <= 5,000

# 확인 지점
# 큐 자료구조로 deque를 쓰는 이유를 시간 복잡도로 설명할 수 있어야 한다.
# 원형 구조를 "앞에서 꺼내 뒤에 넣기"로 표현하는 방법을 스스로 찾아본다. K번째 사람이 제거되기 전에 앞의 몇 몇이 뒤로 이동하는지 세어 본다.

import collections

def solution(n: int, k: int) -> list[int]:
    # 큐 초기화: 1번부터 n번까지 순서대로 담은 deque를 생성한다
    deque = collections.deque(range(1, n+1))

    # 결과 리스트 초기화: 제거된 사람의 번호를 순서대로 담을 빈 리스트
    result = []

    # 반복문: 큐에 사람이 남아 있는 동안 반복
    while deque:
        # 반복문: 앞의 (k-1)명을 큐 맨 앞에서 꺼내 맨 뒤에 다시 추가
        for _ in range(k-1):
            # 큐 맨 앞에서 꺼냄
            current = deque.popleft()
            # 꺼낸 사람을 큐 맨 뒤에 추가
            deque.append(current)
        
        # k번째 사람을 큐 맨 앞에서 꺼내 결과 리스트에 추가 (제거)
        result.append(deque.popleft())

    # 결과 반환
    return result

input_n, input_k = 7, 3
output_result = [3, 6, 2, 7, 5, 1, 4]
print(solution(input_n, input_k))
print(output_result)
print("-----------------------")

input_n, input_k = 5, 2
output_result = [2, 4, 1, 5, 3]
print(solution(input_n, input_k))
print(output_result)
print("-----------------------")

input_n, input_k = 1, 1
output_result = [1]
print(solution(input_n, input_k))
print(output_result)
print("-----------------------")

input_n, input_k = 4, 1
output_result = [1, 2, 3, 4]
print(solution(input_n, input_k))
print(output_result)
print("-----------------------")
