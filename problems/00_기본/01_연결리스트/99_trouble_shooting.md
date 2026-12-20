# Trouble Shooting

## 260919

### (구간 스케줄링) 개념 학습 정리 - 튜플 리스트의 타입 힌트 문법

## 261130

### 개념 학습 정리 - 두 포인터

- 오류

  ```python
      while fast_pointer is not None and fast_pointer.next_node is not None:
          # 이동: 느린 포인터를 한 칸 이동
          slow_pointer.value = slow_pointer.value + 1

          # 이동: 빠른 포인터를 두 칸 이동
          fast_pointer.value = fast_pointer.value + 2
  ```

- 정답

  ```python
      while fast_pointer is not None and fast_pointer.next_node is not None:
          # 이동: 느린 포인터를 한 칸 이동
          slow_pointer = slow_pointer.next_node

          # 이동: 빠른 포인터를 두 칸 이동
          fast_pointer = fast_pointer.next_node.next_node
  ```

- 원인: "한 칸 이동", "두 칸 이동"을 노드의 값(value)에 숫자를 더하는 것으로 작성했다.

- 해결: 연결 리스트의 포인터는 숫자 인덱스가 아니라 노드를 가리키는 참조이므로, 이동은 가리키는 노드를 다음 노드로 바꾸는 것이다.

### 개념 학습 정리 - 두 포인터 (엣지 케이스, 정적 타입 오류)

- 오류

  ```python
  while fast_pointer is not None and fast_pointer.next_node is not None:
      # 이동: 느린 포인터를 한 칸 이동
      slow_pointer = slow_pointer.next_node
  ```

- 정답

  ```python
  while fast_pointer is not None and fast_pointer.next_node is not None:
      assert slow_pointer is not None
      # 이동: 느린 포인터를 한 칸 이동
      slow_pointer = slow_pointer.next_node
  ```

- 원인: 타입 검사기는 변수가 가질 수 있는 타입을 코드 구조로 추적한다.
  - 반복 조건 `fast_pointer is not None and fast_pointer.next_node is not None`은 fast_pointer만 None이 아님을 확인한다.
  - `slow_pointer = slow_pointer.next_node`에서 검사기는 slow_pointer가 None일 수 있다고 판단하고 경고한다.

- 해결: assert은 단언문이다. 단언문은 조건이 참이라고 가정하고, 거짓이면 AssertionError를 발생시켜 실행을 멈추는 문이다. 개발자가 "이 지점에서는 반드시 이 조건이 참이다."라는 가정을 코드에 적어 두고, 가정이 깨지면 즉시 발견하기 위해 쓴다.

### 개념 학습 정리 - 사이클 탐지 (엣지 케이스, is와 ==의 차이)

- 예시:
  ```python
  print(has_cycle(list_to_linked_list([1, 1, 1]))) # False가 나와야 함.
  ```
- 결과: 사이클이 없는데 값이 모두 같은 입력이다. 반복 1에서 slow는 두 번째 노드, fast는 세 번째 노드를 가리키고 값은 둘 다 1이다. slow is fast는 서로 다른 노드라 거짓이지만, slow.value == fast.value로 쓰면 참이 되어 True를 잘못 반환한다.
