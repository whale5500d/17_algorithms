# Trouble Shooting

## 261130

### 개념 학습 정리 - 괄호 검사(엣지 케이스, 분기 처리)

- 오류
  ```python
  # ...
    # 아닐 경우(닫는 괄호)
        else:
            # 조건문: 스택이 비어 있거나, 스택의 맨 위 원소가 현재 문자와 짝이 맞지 않는가
            if len(stack) == 0 or pair[char] is not stack[-1]:
  ```
- 정답

  ```python
  # ...
    # 아닐 경우(닫는 괄호)
        else:
            # 조건문: 스택이 비어 있거나, 스택의 맨 위 원소가 현재 문자와 짝이 맞지 않는가
            if len(stack) == 0 or pair[char] != stack[-1]:
  ```

- 원인:
  - is는 객체의 동일성을 비교한다. 문제는 한 글자짜리 문자열은 CPython에서 "같은 객체로 재사용"되는 구현 세부 사항 때문에 결과가 맞게 나오는 경우가 많다.
  - 하지만 이는 보장된 동작이 아니라서 값을 비교하는 의도에는 ==, !=가 맞다.
- 해결: is not 대신 !=를 써야 한다.

## 261204

### 개념 학습 정리 - 후위 표기식 계산(엣지 케이스, 연산자 판별 조건(실행 에러))

- 오류

  ```python
  if int(token) is not None:
  ```

- 정답

  ```python
  if token in ('+', '-', '*', '/'):
    # 연산자 처리
  else:
    # 스택 추가
  ```

- 원인: int(token)은 None을 반환하지 않는다.
  - int('2')는 2를 반환한다.
  - int('+')는 `ValueError: invalid literal for int() with base 10: '+'`를 반환한다.
  - 조건문이 false되어 else로 가는 일이 없다.

- 해결: 숫자인지가 아니라, 연산자인지로 검사한다.
- 주의: 음수는 '-'로 시작하지만 연산자가 아니다. 따라서, 문자열 포함 검사(`in "+-*/"`)가 아니라 튜플의 멤버십을 사용한다.

### 개념 학습 정리 - 후위 표기식 계산(피연산자 순서(결과 오류))

- 오류

  ```python
  # 마지막 두 피연산자를 꺼냄
  first = stack.pop()
  second = stack.pop()

  # 조건문: 연산자 종류에 따라 계산
  if token == '+': # 덧셈일 경우,
      stack.append(first + second)
  elif token == '-': # 뺼셈일 경우,
      stack.append(first - second)
  elif token == '*': # 곱셈일 경우,
      stack.append(first * second)
  elif token == '/': # 나눗셈일 경우, (0 방향으로 버림)
      stack.append(math.trunc(first / second))
  ```

- 정답

  ```python
  # 마지막 두 피연산자를 꺼냄
  right = stack.pop()
  left = stack.pop()

  # 조건문: 연산자 종류에 따라 계산
  if token == '+': # 덧셈일 경우,
      stack.append(left + right)
  elif token == '-': # 뺼셈일 경우,
      stack.append(left - right)
  elif token == '*': # 곱셈일 경우,
      stack.append(left * right)
  elif token == '/': # 나눗셈일 경우, (0 방향으로 버림)
      stack.append(math.trunc(left / right))
  ```

- 원인: 먼저 꺼낸 값은 오른쪽 피연산자이고, 나중에 꺼낸 값이 왼쪽 피연산자다. 그런데 기존에는 순서가 거꾸로다. 뺄셈과 나눗셈은 순서가 결과에 영향을 준다.

- 해결: 변수명을 역할이 드러나게 바꾸고, 계산식에서 왼쪽 피연산자를 앞에 둔다.
