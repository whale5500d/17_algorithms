# 후위 표기식 계산(postfix expression evaluation)
# 연산자가 피연산자 뒤에 오는 표기식(예: `3 4 +`)의 값을 계산하는 유형
# 앞에서 푼 괄호 검사와 같은 스택 구조
# 열린 괄호 대신 피연산자(operand)를 쌓는다.
# 괄호와 연산자 우선순위 없이 왼쪽에서 오른쪽으로 한 번 읽는 것만으로 계산할 수 있다.

# 스택이 필요한 이유
# 연산자를 만나면 그 앞에서 가장 최근에 나온 피연산자 두 개가 대상이다.
# 가장 최근 것과 대응하는 구조라서 괄호 검사와 같은 LIFO와 일치한다.
# 피연산자는 스택에 쌓고, 연산자를 만나면 두 개를 꺼내 계산한 결과를 다시 스택에 쌓는다.

# 기초 문제 제시
# 공백으로 구분된 토큰(token)의 리스트 tokens가 후위 표기식으로 주어질 때, 계산 결과를 정수로 반환하라.
# 연산자는 +, -, *, / 네 가지고, 피연산자는 정수다.
# 나눗셈은 0 방향으로 버림(truncation toward zero)하며, 표기식은 항상 올바르고 0으로 나누는 경우는 없다.

# 직접 정리해볼 5가지
# 토큰 분류
# 피연산자 처리
# 꺼내는 순서
# 나눗셈
# 최종 반환값
import math

def solution(input_list: list[str]) -> int:
    # 스택 초기화: 아직 연산에 쓰이지 않은 피연산자를 담는 리스트
    stack = []

    # 반복문: 토큰을 순서대로 순회
    for token in input_list:
        # 조건문: 현재 토큰이 연산자인가?
        if token in ('+', '-', '*', '/'):
            # 마지막 두 피연산자를 꺼냄
            right = stack.pop()
            left = stack.pop()
            
            # 조건문: 연산자 종류에 따라 계산
            if token == '+': # 덧셈일 경우,
                stack.append(left + right)
            elif token == '-': # 뺄셈일 경우,
                stack.append(left - right)
            elif token == '*': # 곱셈일 경우,
                stack.append(left * right)
            elif token == '/': # 나눗셈일 경우, (0 방향으로 버림)
                stack.append(math.trunc(left / right))
        # 아닐 경우
        else:
            # 만족 시: 정수로 변환 후, 스택에 추가
            stack.append(int(token))
    
    # 스택에 남아있는 하나의 값 반환
    return stack[0]

input_list = ['2', '1', '+', '3', '*']
output_result = 9 # (2+1)*3
print(solution(input_list))
print(output_result)
print('----------------------')

input_list = ['4', '13', '5', '/', '+']
output_result = 6 # 4+(13/5)
print(solution(input_list))
print(output_result)
print('----------------------')

input_list = ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]
output_result = 22 # 10*(6/((9+3)*(-11)))+17+5, 6/(-132)는 '0 뒤 버림'으로 0, 따라서 10*0+17+5
print(solution(input_list))
print(output_result)
print('----------------------')

input_list = ['7']
output_result = 7 # 연산자 없이 피연산자 하나
print(solution(input_list))
print(output_result)
print('----------------------')

input_list = ['3', '4', '-']
output_result = -1 # 뺄셈에서 순서
print(solution(input_list))
print(output_result)
print('----------------------')

input_list = ['-3', '2', '/']
output_result = -1 # 음수 나눗셈의 버림 방향
print(solution(input_list))
print(output_result)
print('----------------------')

input_list = ['3', '-4', '*']
output_result = -12 # 음수 피연산자
print(solution(input_list))
print(output_result)
print('----------------------')