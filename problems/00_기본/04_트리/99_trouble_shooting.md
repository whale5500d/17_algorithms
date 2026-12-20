# Trouble Shooting

## 261205

### 개념 학습 정리 - 존재 여부 (배열과 Set의 비교)

- 기존

  ```python
  hash = []

  for value in input_list:
    if value in hash:
      # ...

    hash.append(value)
  ```

- 개선

  ```python
  hash = set()

  for value in input_list:
    if value in hash:
      # ...

    hash.add(value)
  ```

- 원인: list의 in은 O(N), set의 in은 평균 O(1)이므로, 속도 개선이 가능하다.

### 개념 학습 정리 - 빈도수 (초기값 오류)

- 오류

  ```python
  if not count_by_value.get(value):
      count_by_value[value] = 0
  else:
      count_by_value[value] = count_by_value[value] + 1
  ```

- 정답

  ```python
  count_by_value[value] = count_by_value.get(value, 0) + 1
  ```

- 원인: 첫 등장에 0으로 저장하고, 횟수가 0이면 not 0이 참이 되어 다음 등장에서 0으로 되돌린다. [2, 2, 2]의 횟수가 계속 0이 된다.
- 해결: 기본값 default를 조회하는 get 방식을 사용한다.

## 261212

### 개념 학습 정리 - 접두사 판정 (파이썬에서 유니 코드 사용 방법)

- 개념: ord()는 문자 하나를 받아 그 문자의 유니코드 코드 포인트(Unicode code point, 문자에 부여된 정수 번호)를 반환하는 내장 함수
- 반대: chr()는 정수를 문자로 바꾸는 함수
- 설명: 영어 소문자 a부터 z까지는 코드 포인트가 97부터 122까지 연속으로 배정되어 있다. 따라서 ord(char)에서 ord('a')를 빼면 a는 0부터 z는 25가 되어 26칸 리스트의 인덱스를 쓸 수 있다.
