# 구조 상호 구현(queue using two stacks)
# 스택은 LIFO이고 큐는 FIFO이다.
# 스택 두 개를 연결하면 스택만으로 FIFO 동작을 만들 수 있다.
# 스택은 원소를 옮길 때 순서가 한 번 뒤집히므로, 두 번 옮기면 원래의 입력 순서가 복원된다.

# 표 1. 두 스택의 역할
# stack_in:  push된 원소를 쌓는 입력용 스택.
# stack_out: 앞에서 꺼낼 원소를 보관하는 출력용 스택. 이 스택의 맨 위가 큐의 맨 앞.

# 문제: 스택 두 개로 큐 구현
# 명령어 문자열 리스트가 주어진다. 큐의 동작을 스택 두 개(list의 append와 pop()만 사용)로 구현하여 명령을 순서대로 처리하고, 출력이 있는 명령의 결과를 순서대로 담은 리스트를 반환한다.

# 명령어 정의
# push X: 정수 X를 큐의 뒤에 추가, 출력 없음.
# pop: 큐의 맨 앞 정수를 제거하고 그 값을 출력. 큐가 비어 있으면 -1. 출력 있음.
# peek: 큐의 맨 앞 정수를 출력(제거하지 않음). 큐가 비어 있으면 -1. 출력 있음.
# empty: 큐가 비어 있으면 1, 아니면 0을 출력. 출력 있음.

# 제약
# 명령 수 <= 100,000, 정수 X는 1 이상 100,000 이하.
# deque, list.pop(0), 인덱스 0 접근(stack[0])은 사용하지 않는다.
# 스택 연산(append, pop(), 맨 위 조회 stack[-1], 길이 확인)만 사용한다.
# 명령 하나당 평균(amortized) O(1)이어야 한다.

def solution(input_list: list[str]) -> list[int]:
    # 입력용 스택 초기화: push된 원소를 쌓을 빈 리스트
    input_stack = []

    # 출력용 스택 초기화: 앞에서 꺼낼 원소를 보관할 빈 리스트(맨 위가 큐의 맨 앞)
    output_stack = []

    # 결과 리스트 초기화: 출력이 있는 명령의 결과를 순서대로 담을 빈 리스트
    result = []

    # 반복문: 명령어 문자열을 순서대로 순회
    for command_string in input_list:
        # 명령 문자열을 공백 기준으로 분리 (split)하여 명령어 이름을 읽음
        parts = command_string.split()
        command = parts[0]

        # 조건문: 명령어가 push이면
        if command == 'push':
            # 인자를 정수로 변환해 입력용 스택에 추가 (append)
            input_stack.append(int(parts[1]))

        # 조건문: 명령어가 pop이면
        elif command == 'pop':
            # 출력용 스택이 비어 있으면, 입력용 스택의 원소를 모두 꺼내 출력용 스택으로 옮김
            if not output_stack:
                while len(input_stack) > 0: output_stack.append(input_stack.pop())    
            
            # 두 스택이 모두 비어 있으면 -1, 아니면 출력용 스택 맨 위를 꺼내(pop) 결과 리스트에 추가
            if not output_stack:
                result.append(-1)
            else:
                result.append(output_stack.pop())
                

        # 조건문: 명령어가 peek이면
        elif command == 'peek':
            # 출력용 스택이 비어 있으면, 입력용 스택의 원소를 모두 꺼내 출력용 스택으로 옮김
            if not output_stack:
                while len(input_stack) > 0: output_stack.append(input_stack.pop())
            
            # 두 스택이 모두 비어 있으면 -1, 아니면 출력용 스택 맨 위(조회만, 제거하지 않음)를 결과 리스트에 추가
            if not output_stack:
                result.append(-1)
            else:
                result.append(output_stack[-1])

        # 조건문: 명령어가 empty이면
        elif command == 'empty':
            # 두 스택이 모두 비어 있으면 1, 아니면 0을 결과 리스트에 추가
            if len(output_stack) == 0 and len(input_stack) == 0:
                result.append(1)
            else:
                result.append(0)

    # 결과 반환
    return result

input_list = ["push 1", "push 2", "peek", "pop", "push 3", "pop", "pop", "pop", "empty"]
output_result = [1, 1, 2, 3, -1, 1]
print(solution(input_list))
print(output_result)
print("------------------------")

input_list = ["empty"]
output_result = [1]
print(solution(input_list))
print(output_result)
print("------------------------")

input_list = ["push 4", "push 5", "pop", "push 6", "peek", "pop", "pop"]
output_result = [4, 5, 5, 6]
print(solution(input_list))
print(output_result)
print("------------------------")

input_list = ["pop", "peek"]
output_result = [-1, -1]
print(solution(input_list))
print(output_result)
print("------------------------")