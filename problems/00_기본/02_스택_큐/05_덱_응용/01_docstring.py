# 덱 응용(deque)
# 앞에서 배우는 deque(덱)은 양쪽 끝에서 삽입 삭제가 모두 O(1)이다. 스택(한쪽만 사용)과 큐(넣는 쪽과 뺴는 쪽이 고정)는 이 중 일부 연산만 쓰는 특수한 경우다.
# 이번 문제는 양쪽 연산을 모두 직접 다룬다.

# deque 연산과 시간 복잡도
# | 동작 | 연산 | 시간 복잡도 |
# | --- | --- | --- |
# | 뒤에 삽입 | append(x) | O(1) |
# | 앞에 삽입 | appendleft(x) | O(1) |
# | 뒤에서 삭제 | pop() | O(1) |
# | 앞에서 삭제  | popleft() | O(1) |
# | 뒤 원소 조회 | deque[-1] | O(1) |
# | 앞 원소 조회 | deque[0] | O(1) |

# 적용 신호
# 양쪽 끝 접근: "앞에서도 뒤에서도 넣고 뺀다", "양 끝에서 비교"
# 명령어 처리: "다음 명령을 처리한다"

# 문제: 덱 명령 처리기
# 명령어 문자열 리스트가 주어진다.
# 다음 명령을 순서대로 처리하고, 출력이 있는 명령의 결과를 순서대로 담은 리스트를 반환한다.

"""
표 3. 명령어 정의

명령	       동작                                              출력
push_front X. 정수 X를 덱의 앞에 추가.                           	없음.
push_back X	  정수 X를 덱의 뒤에 추가.                              없음.
pop_front	  덱의 맨 앞 정수를 제거하고 그 값을 출력. 덱이 비어 있으면 -1.	있음.
pop_back	  덱의 맨 뒤 정수를 제거하고 그 값을 출력. 덱이 비어 있으면 -1.	있음.
size	      덱에 들어 있는 정수의 개수를 출력.	                   있음.
empty	      덱이 비어 있으면 1, 아니면 0을 출력.                     있음.
front	      덱의 맨 앞 정수를 출력(제거하지 않음). 비어 있으면 -1.	   있음.
back	      덱의 맨 뒤 정수를 출력(제거하지 않음). 비어 있으면 -1.	   있음.
"""

# 제약: 명령 수 <= 10,000, 정수 X는 1이상 100,000 이하이다.

import collections
def solution(input_list: list[str]) -> list[int]:
    # 덱 초기화: 정수를 담을 빈 deque 생성
    deque = collections.deque()

    # 결과 리스트 초기화: 출력이 있는 명령의 결과를 순서대로 담을 빈 리스트
    result = []

    # 반복문: 명령어 문자열을 순서대로 순회
    for command_str in input_list:
        # 명령 문자열을 공백 기준으로 분리(split)하여 명령어 이름과 인자를 구분
        parts = command_str.split()
        command = parts[0]

        # 조건문: 명령어가 push_front이면
        if command == "push_front":
            # 인자를 정수로 변환해 덱 앞에 추가 (appendleft)
            deque.appendleft(int(parts[1]))

        # 조건문: 명령어가 push_back이면
        elif command == "push_back":
            # 인자를 정수로 변환해 덱 뒤에 추가 (append)
            deque.append(int(parts[1]))

        # 조건문: 명령어가 pop_front이면
        elif command == "pop_front":
            # 덱이 비어 있으면 -1, 아니면 맨 앞 원소를 꺼내(popleft) 결과 리스트에 추가
            if not deque:
                result.append(-1)
            else:
                result.append(deque.popleft())

        # 조건문: 명령어가 pop_back이면
        elif command == "pop_back":
            # 덱이 비어 있으면 -1, 아니면 맨 뒤 원소를 꺼내(pop) 결과 리스트에 추가
            if not deque:
                result.append(-1)
            else:
                result.append(deque.pop())

        # 조건문: 명령어가 size이면
        elif command == "size":
            # 덱의 길이를 결과 리스트에 추가
            result.append(len(deque))

        # 조건문: 명령어가 empty이면
        elif command == "empty":
            # 덱이 비어 있으면 1, 아니면 0을 결과 리스트에 추가
            if not deque:
                result.append(1)
            else:
                result.append(0)

        # 조건문: 명령어가 front이면
        elif command == "front":
            # 덱이 비어 있으면 -1, 아니면 맨 앞 원소(조회만, 제거하지 않음)를 결과 리스트에 추가
            if not deque:
                result.append(-1)
            else:
                result.append(deque[0])
        
        # 조건문: 명령어가 back이면
        elif command == "back":
            # 덱이 비어 있으면 -1, 아니면 맨 뒤 원소(조회만, 제거하지 않음)를 결과 리스트에 추가
            if not deque:
                result.append(-1)
            else:
                result.append(deque[-1])

    # 결과 반환
    return result

input_list = ["push_back 1", "push_front 2", "front", "back", "size", "empty", "pop_front", "pop_back", "pop_front", "size", "empty", "pop_back", "push_front 3", "empty", "front"]
output_result = [2, 1, 2, 0, 2, 1, -1, 0, 1, -1, 0, 3]
print(solution(input_list))
print(output_result)
print("-----------------------")


input_list = ["pop_front", "size", "empty"]
output_result = [-1, 0, 1]
print(solution(input_list))
print(output_result)
print("-----------------------")


input_list = ["push_back 5", "back", "front"]
output_result = [5, 5]
print(solution(input_list))
print(output_result)
print("-----------------------")