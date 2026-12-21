# 연결 리스트 사이클 탐지(cycle detection)
# 연결 리스트를 따라가다 보면 None을 만나지 못하고 이미 지나간 노드로 되돌아오는 구조를 사이클이라 한다.
# 마지막 노드의 next_node가 None이 아니라 리스트 중간의 어떤 노드를 가리킬 때 생긴다.
# 이 문제는 사이클의 존재 여부를 판별한다.

# 중간 노드 찾기와 이어지는 지점
# 앞에서 fast가 끝(None)에 도착하는 순간을 이용해 중간을 찾았다.
# 사이클이 있으면 끝이 없어서 fast는 None에 도달하지 못하고 계속 순환한다.
# 이때 같은 두 포인터가 순환 안에서 서로 만나는지를 판별 기준으로 쓴다.
# 길이를 셀 수 없으므로 앞에서 정리한 "순회 횟수를 줄이는 대안"이 아니라 사실상 필요한 방법이 된다.

# 문제
# 단일 연결 리스트의 head가 주어질 때
# 사이클이 있으면 True, 없으면 False를 반환하라.
# 사이클이 있는 입력은 list_to_linked_list만으로 만들 수 없어서, 마지막 노드를 특정 위치의 노드에 연결하는 테스트용 도구가 필요하다. (이것은 문제의 일부가 아니므로 미리 제시한다.)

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

# 직접 정리해볼 지점 5가지
# 종료 조건 2가지: 사이클이 없을 때 반복이 끝나는 조건과 사이클이 있을 때 반복이 끝나는 조건을 각각 정한다. 둘 중 어느 것이 반복 조건이고 어느 것이 반복 안의 검사인지 구분한다.
# 비교 대상: 두 포인터가 만났는지를 slow.value == fast.value로 비교하면 어떤 입력에서 틀리는지 확인한다. [1, 1, 1](사이클 없음)으로 직접 추적해본다. is와 ==의 차이와 연결된다.
# 비교 시점: 두 포인터를 이동한 뒤에 비교해야 하는 이유를 확인한다. 이동 전에 비교하면 시작 위치(둘 다 head)에서 곧바로 같아져 항상 True가 된다.
# 만남이 보장되는 이유: 순환 안에서 fast는 한 번의 반복마다 slow와의 거리가 1씩 줄어든다. 거리가 0이 될 때까지 줄어들 뿐 건너뛰지 못하는 이유를 작은 사이클(노드 3개)에서 직접 추적해 확인한다.
# 타입 검사기 경고
def has_cycle(head: ListNode | None) -> bool:
    # 느린 포인터 초기화: head에서 시작
    slow = head
    
    # 빠른 포인터 초기화: head에서 시작
    fast = head
    
    # 반복문: 빠른 포인터와 빠른 포인터의 다음 노드가 모두 None이 아닌 동안 반복
    while fast is not None and fast.next_node is not None:
        # 타임 검사기 대응: 느린 포인터가 None이 아님을 단언
        assert slow is not None
        # 이동: 느린 포인터를 한 칸 이동
        slow = slow.next_node
        # 이동: 빠른 포인터를 두 칸 이동
        fast = fast.next_node.next_node
        # 조건문: 두 포인터가 같은 노드를 가리키는가
        if slow is fast:
            # 만족 시: 사이클이 존재하므로 True 반환
            return True
    
    # 반복문 종료: 빠른 포인터가 끝(None)에 도달했으므로 사이클이 없음, False 반환
    return False

def create_cycle(head: ListNode | None, position: int) -> ListNode | None:
    # position이 -1이면 사이클을 만들지 않고 그대로 진행
    if head is None or position < 0:
        return head

    # 사이클의 진입 노드를 찾고, 마지막 노드를 찾는 한 번의 순회
    entry_node = None
    tail_node = head
    index = 0
    while True:
        if index == position:
            entry_node = tail_node
        if tail_node.next_node is None:
            break
        tail_node = tail_node.next_node
        index += 1

    # 마지막 노드의 next_node를 진입 노드로 연결
    tail_node.next_node = entry_node
    return head

print(has_cycle(create_cycle(list_to_linked_list([3, 2, 0, -4]), position=1))) # True(마지막 노드가 값 2의 노드를 되돌아감)
print(has_cycle(create_cycle(list_to_linked_list([1, 2]), position=0))) # True(마지막 노드가 head로 되돌아감)
print(has_cycle(create_cycle(list_to_linked_list([1]), position=0))) # True(자기 자신을 가리키는 사이클)
print(has_cycle(create_cycle(list_to_linked_list([1, 2, 3]), position=-1))) # False
print(has_cycle(create_cycle(list_to_linked_list([1]), position=1))) # False
print(has_cycle(create_cycle(list_to_linked_list([]), position=1))) # False
print(has_cycle(list_to_linked_list([1, 1, 1]))) # False