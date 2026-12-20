# 괄호 검사(valid parentheses)
# 소괄호 (), 중괄호 {}, 대괄호 []로만 이루어진 문자열이 올바르게 열리고 닫혔는지 판별하는 유형이다.
# 스택의 LIFO 성질이 가장 단순한 형태로 드러나는 문제다.

# 기초 문제 제시
# (, ), {, }, [, ] 로만 이루어진 문자열 text가 주어질 때, 올바른 괄호이면 True, 아니면 False를 반환하라.
# 올바른 괄호의 조건은 세 가지다.
#   열린 괄호는 같은 종류의 닫는 괄호로 닫혀야 한다.
#   열린 괄호는 올바른 순서로 닫혀야 한다.
#   모든 닫는 괄호는 대응하는 열린 괄호를 가져야 한다.

# 경계 케이스
# ( -> False (열린 괄호가 남음)
# ) -> False (스택이 빈 상태에서 닫는 괄호)
# (( -> False
# )) -> False
# "" -> True (빈 문자열은 위반 조건이 없으므로 올바른 것으로 본다.)

# 직접 정리해볼 5가지
# 스택에 넣는 것: 열린 괄호를 만났을 때 무엇을 스택에 넣는지 정한다. 문자 그대로 넣는 방법과, 대응하는 닫는 괄호를 넣는 방법이 있고, 각 닫는 괄호를 만났을 때의 비교가 어떻게 달라지는지 생각한다.
# 닫는 괄호를 만났을 때 확인할 두 가지: 스택이 비어 있는지와, 맨 위 원소가 짝이 맞는지다. 이 두 검사의 순서를 바꾸면 어떤 입력에서 IndexError가 나는지 직접 추적한다. 경계 케이스 ")"가 이 검사를 확인하는 입력이다.
# 짝 대응표: 열린 괄호와 닫는 괄호의 짝을 어떻게 저장하는지 정한다. 괄호 종류마다 if 분기를 쓰는 방법과 딕셔너리를 쓰는 방법을 비교한다. 앞에서 메모이제이션을 쓴 dict가 이 구조다.
# 반복이 끝난 뒤의 검사: 모든 문자를 처리했을 때 True를 바로 반환하면 어떤 입력에서 틀리는지 확인한다. 경계 케이스 "(", "(("가 해당한다. 반환값을 어떤 조건으로 정해야 하는지 판단한다.
# ([)]의 추적: 이 입력이 False인 이유를 스택의 상태 변화로 직접 적어본다. 어느 문자에서 짝이 맞지 않는지 확인한다.
def solution(input_value: str) -> bool:
    # 스택 초기화: 아직 닫히지 않은 열린 괄호를 담는 리스트
    stack = []

    # 짝 대응표 초기화: 닫는 괄호를 키로, 대응하는 열린 괄호를 값으로 하는 딕셔너리
    pair = {
        "]": "[",
        "}": "{",
        ")": "(",
    }

    # 반복문: 문자열의 문자를 순서대로 순회
    for char in input_value:
        # 조건문: 현재 문자가 열린 괄호인가
        if char in pair.values():
            # 만족 시: 스택에 추가
            stack.append(char)
        # 아닐 경우(닫는 괄호)
        else:
            # 조건문: 스택이 비어 있거나, 스택의 맨 위 원소가 현재 문자와 짝이 맞지 않는가
            if len(stack) == 0 or pair[char] != stack[-1]:
                # 만족 시: 올바르지 않은 괄호이므로 False 반환
                return False
            # 짝이 맞으면: 스택에서 맨 위 원소를 꺼냄
            else:
                stack.pop()

    # 반복 종료 후: 스택이 비어 있는지 여부를 반환
    return len(stack) == 0

input_value = "()"
output_result = True
print(solution(input_value))
print(output_result)
print("==========================================")

input_value = "()[]{}"
output_result = True
print(solution(input_value))
print(output_result)
print("==========================================")

input_value = "(]"
output_result = False
print(solution(input_value))
print(output_result)
print("==========================================")

input_value = "([)]"
output_result = False
print(solution(input_value))
print(output_result)
print("==========================================")

input_value = "{[]}"
output_result = True
print(solution(input_value))
print(output_result)
print("==========================================")

input_value = "("
output_result = False
print(solution(input_value))
print(output_result)
print("==========================================")

input_value = ")"
output_result = False
print(solution(input_value))
print(output_result)
print("==========================================")

input_value = "(("
output_result = False
print(solution(input_value))
print(output_result)
print("==========================================")

input_value = "))"
output_result = False
print(solution(input_value))
print(output_result)
print("==========================================")

input_value = ""
output_result = True
print(solution(input_value))
print(output_result)
print("==========================================")
