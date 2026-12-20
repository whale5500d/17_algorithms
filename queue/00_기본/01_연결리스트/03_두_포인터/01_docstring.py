# 두 포인터 응용(fast/slow pointer)
# 같은 리스트를 속도가 다른 두 포인터로 동시에 순회하는 기법
# 느린 포인터(slow)는 한 번에 한 칸, 빠른 포인터(fast)는 두 칸 이동한다.
# 이 유형은 중간 노드 찾기, 사이클 탐지, 뒤에서 K번째 노드 찾기로 나뉘고, 첫 문제는 중간 노드 찾기로 진행한다.

# 앞서 푼 배열 투 포인터와 달라지는 점
# 배열 투 포인터는 양 끝에서 시작해 가운데로 좁혀왔고 두 포인터가 만나는 위치가 종료 조건이었다.
# 연결 리스트는 두 가지 제약이 있다.
# 마지막 노드의 위치를 모르고(길이를 알려면 한 번 순회해야 한다.), 뒤에서 앞으로 이동할 수 없다.
# 그래서 같은 출발점에서 속도 차이를 이용한다.
# 빠른 포인터가 끝에 도달했을 때 느린 포인터는 정확히 절반만큼 이동해 있다.

# 중간 노드를 찾는 두 가지 방법
# | 구분 | 길이를 먼저 세는 방법 | 빠른/느린 포인터 방법 |
# | --- | --- | --- |
# | 순회 횟수 | 길이 계산 한 번, 중간까지 이동 한 번(총 약 1.5회) | 한 번 |
# | 시간복잡도 | O(N) | O(N) |
# | 공간복잡도 | O(1) | O(1) |
# | 필요한 변수 | 길이, 현재 노드 | slow, fast |

# 두 방법의 복잡도는 같다. 순회 횟수가 줄어든다는 점과 이 기법이 사이클 탐지로 확장된다는 점이 두 포인터 방법을 쓰는 이유다.

# 기초 문제 제시
# 단일 연결 리스트의 head가 주어질 때, 중간 노드를 반환하라.
# 노드가 짝수 개면 중간이 두 개이므로 두 번째 중간 노드를 반환한다.
# 리스트에는 노드가 1개 이상 있다. 반환값이 노드이므로 결과 확인은 반환된 노드부터 linked_list_to_list로 변환해서 한다.
# 노드 클래스와 변환 함수는 앞에서 만든 것을 재사용한다.
# ListNode | None 문법을 그대로 사용해도 된다.

# 예시(변환과 출력은 list 기준, 반환된 노드부터 끝까지의 값)
# 입력: [1, 2, 3, 4, 5]
# 출력: [3, 4, 5] # 중간 노드는 값 3

# 경계 케이스
# 짝수 개: [1, 2, 3, 4, 5, 6] -> [4, 5, 6] # 두 번째 중간 노드
# 노드 하나: [7] -> [7]
# 노드 둘: [1, 2] -> [2]

# 정리해볼 지점 5가지
# 초기값: slow와 fast를 각각 어디에서 시작해야 하는지 정한다.
# 이동 규칙: 반복 한 번에 slow와 fast를 각각 몇 칸씩 옮기는지 정한다. fast를 두 칸 옮기는 코드가 fast.next.next를 접근한다는 점에서 어떤 값이 None일 수 있는지 생각한다.
# 종료 조건: fast와 fast.next 두 가지를 모두 검사해야 하는 이유를 확인한다. 노드가 홀수 개일 때와 짝수 개일 때 반복이 끝나는 시점에 fast가 각각 어디에 있는지 직접 추적한다.
# 검사 순서: fast is not None and fast.next is not None에서 두 조건의 순서를 바꾸면 어떤 입력에서 AttributeError가 나는지 확인한다. 앞에서 푼 insert_back의 반복 조건에서 current_node와 current_node.next_node 중 무엇을 검사하는지 구분한 것과 같은 유형이다.
# 반환값과 홀짝 처리: 반복이 끝났을 때 slow가 홀수 개일 때와 짝수 개일 때 각각 문제가 요구한 노드를 가리키는지 확인한다. 별도의 분기 없이 하나의 코드로 처리되는지 판단한다.

class ListNode:
    def __init__(self, value: int=0, next_node: "ListNode | None" = None):
        self.value = value
        self.next_node = next_node

def list_to_linked_list(values: list[int]) -> ListNode | None:
    # 더미 노드 생성: 값이 없는 임시 노드 생성
    dummy_node = ListNode()

    # 꼬리 포인터 초기화: 지금까지 만든 리스트의 마지막 노드를 가리킴
    tail_node = dummy_node

    # 반복문: 리스트의 값을 순서대로 순회
    for value in values:
        # 새 노드 생성
        new_node = ListNode(value)
        # 꼬리 노드의 next_node에 새 노드 연결
        tail_node.next_node = new_node
        # 꼬리 포인터를 새 노드로 이동
        tail_node = new_node

    # 더미 노드의 다음 노드를 반환 (빈 리스트면 None)
    return dummy_node.next_node

def linked_list_to_list(head: ListNode | None) -> list[int]:
    # 결과를 담을 리스트 초기화
    result = []

    # 현재 노드 초기화: head에서 시작
    current_node = head

    # 반복문: 현재 노드가 None이 아닌 동안 반복
    while current_node is not None:
        # 현재 노드의 값을 결과에 추가
        result.append(current_node.value)
        # 현재 노드를 다음 노드로 이동
        current_node = current_node.next_node
    
    # 결과 반환
    return result

def find_middle_node(head: ListNode | None) -> ListNode | None:
    # 느린 포인터 초기화: head에서 시작
    slow_pointer = head

    # 빠른 포인터 초기화" head에서 시작
    fast_pointer = head

    # 반복문: 빠른 포인터와 빠른 포인터의 다음 노드가 모두 None이 아닌 동안 반복
    # 짝수 개: fast_pointer가 마지막 노드를 건너 뛰어 fast_pointer 자체가 None이다.
    # 홀수 개: fast_pointer가 마지막 노드에 멈추고 fast_pointer.net_node가 None이다.
    while fast_pointer is not None and fast_pointer.next_node is not None:
        assert slow_pointer is not None
        # 이동: 느린 포인터를 한 칸 이동
        slow_pointer = slow_pointer.next_node

        # 이동: 빠른 포인터를 두 칸 이동
        fast_pointer = fast_pointer.next_node.next_node

    # 중간 노드 반환: 반복이 끝났을 때 느린 포인터
    return slow_pointer

print(linked_list_to_list(find_middle_node(list_to_linked_list([1, 2, 3, 4, 5]))))
print(linked_list_to_list(find_middle_node(list_to_linked_list([1, 2, 3, 4, 5, 6]))))
print(linked_list_to_list(find_middle_node(list_to_linked_list([7]))))
print(linked_list_to_list(find_middle_node(list_to_linked_list([1, 2]))))