# 오름차순으로 정렬된 두 단일 연결 리스트를 하나의 정렬된 리스트로 합치는 유형이다.
# 정렬된 두 연결 리스트 병합(merge two sorted lists)
# 새 노드를 만들지 않고 깆돈 노드의 next_node만 바꿔서 이어 붙인다.

# 앞에서 배운 개념과의 관계
# 앞에서 정리한 병합 정렬의 병합 단계와 같은 구조다.
# 두 정렬된 묶음의 맨 앞을 비교해 작은 쪽을 결과에 붙이는 과정을 반복한다.
# 배열 투 포인터(인덱스 두 개)가 연결 리스트에서는 노드 참조 두 개로 바뀐다.

# 배열 병합과 연결 리스트 병합 비교
# | 구분 | 배열 | 연결 리스트 |
# | --- | --- | --- |
# | 결과 저장 | 새 배열이 필요하다. 공간 O(N+M) | 기존 노드를 재연결한다. 공간 O(1) |
# | 두 포인터 | 인덱스 두 개 | 노드 참조 두 개 |
# | 한쪽이 먼저 끝났을 때 | 남은 원소를 하나씩 복사한다. | 남은 쪽의 head를 한 번 연결하면 끝난다. |

# 앞에서 푼 list_to_linked_list의 구조(더미 노드와 꼬리 포인터)가 그대로 재사용된다. 달라지는 것은 새 노드를 만드는 대신, 두 리스트 중 한쪽의 기존 노드를 꼬리에 연결한다는 점이다.

# 기초 문제 제시
# 오름차순으로 정렬된 두 단일 연결 리스트의 head인 list1, list2가 주어질 때, 하나의 정렬된 리스트로 병합하고 새로운 head를 반환하라.
# 새 노드를 만들지 않고 기존 노드를 재연결해야 한다. 노드 클래스와 변환 함수는 앞에서 만든 것을 재사용한다.

# 예시 (변환과 출력은 list 기준)
# [1, 2, 4], [1, 3, 4] -> [1, 1, 2, 3, 4, 4]
# [1, 3, 5], [2, 4, 6] -> [1, 2, 3, 4, 5, 6]
# [1, 2, 3], [4, 5, 6] -> [1, 2, 3, 4, 5, 6] # 한쪽이 먼저 끝남
# [], [0] -> [0]
# [], [] -> []
# [1], [1] -> [1, 1]

# 병합 후에는 원리 두 리스트의 노드가 결과 리스트로 재사용되어 연결이 바뀐다.
# 그래서 병합한 뒤에는 list1, list2를 원래 리스트로 출력해서 확인한ㄹ 수 없고, 결과는 반환된 head에서만 확인한다.

# 직접 정리해볼 5가지
# 비교와 선택: 두 포인터가 가리키는 노드의 값을 비교해 어느 쪽을 꼬리에 붙일지 정한다. 값이 같을 때 어느 쪽을 먼저 붙이는지가 결과에 영향을 주는지, 앞에서 정렬 개념 정리에서 다룬 안정성(stability)과 연결해 생각해본다.
# 연결 후 이동: 선택한 노드를 꼬리에 연결한 뒤 움직여야 하는 포인터가 두 개다. 꼬리 포인터와 선택된 쪽 리스트의 포인ㅌ너가 각각 무엇으로 바뀌는지 정한다. 연결과 이동의 순서를 바꾸면 어떤 입려겡서 틀리는지 추적해본다.
# 반복 조건과 남은 쪽 처리: 반복이 계속되는 조건과, 반복이 끝났을 때 둘 중 하나가 None이 되는 이유를 확인한다. 남은 쪽 전체를 어떻게 한 번에 연결하는지 판단한다. 이 처리를 빠트리면 어떤 입력(예: 세 번째 예시)에서 틀리는지 확인한다.
# 더미 노드의 역할: 더미 노드가 없을 때 결과 리스트의 head를 정하려면 어떤 분기가 피룡한지, 더미 노드가 이를 어떻게 없애는지 정리한다. 앞에서 푼 delete_value의 더미 노드와 비교한다.
# 타입 검사기와 경계 케이스: 반복 조건이 list1과 list2 두 변수를 모두 검사하는 경우, 안쪽에서 .value 접근 시 경고가 나지 않는 이유를 앞에서 slow_pointer에서 경고가 난 경우와 비교해 생각한다. 빈 리스트 두 개, 한쪽만 빈 리스트, 길이가 다른 경우를 직접 실행해서 확인한다.

# 시간복잡도는 두 리스트의 노드를 각각 한 번씩만 지나므로 O(N+M)이다.
# 공간복잡도는 더미 노드 하나 외에 새 노드를 만들지 않으므로 O(1)이다.
# 반복문 풀이를 완성한 뒤에 재귀 풀이도 비교할 수 있다.
# 재귀는 호출 깊이가 N+M이 되어 공간복잡도가 O(N+M)으로 늘어난다는 점을 앞에서 배운 호출과 반환의 순서로 확인할 수 있다.

class ListNode:
    def __init__(self, value: int=0, next_node: "ListNode | None"=None):
        self.value = value
        self.next_node = next_node

def list_to_linked_list(values: list[int]) -> ListNode | None:
    # 더미 노드 생성: 값이 없는 임시 노드 설정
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

def merge_two_sorted_lists(list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
    # 더미 노드 생성: 결과 리스트의 임시 시작 노드
    dummy_node = ListNode()

    # 꼬리 포인터 초기화: 결과 리스트의 마지막 노드를 가리킴 (처음에는 더미 노드)
    tail_node = dummy_node

    # 반복문: list1과 list2가 모두 None이 아닌 동안 반복
    while list1 is not None and list2 is not None:
        # 조건문: list1의 현재 노드 값이 list2의 현재 노드 값 이하인가
        if list1.value <= list2.value:
            # 만족 시: list1의 현재 노드를 꼬리 노드의 next_node에 연결
            tail_node.next_node = list1
            # 이동: list1를 다음 노드로 갱신
            list1 = list1.next_node
        # 아닐 경우
        else:
            # list2의 현재 노드를 꼬리 노드의 next_node에 연결
            tail_node.next_node = list2
            # 이동: list2를 다음 노드로 갱신
            list2 = list2.next_node
        
        # 이동: 꼬리 포인터를 방금 연결한 노드로 갱신
        tail_node = tail_node.next_node
    
    # 반복 종료 후: 둘 중 None이 아닌 쪽 전체를 꼬리 노드의 next_node에 한 번에 연결
    if list1 is not None:
        tail_node.next_node = list1
    else:
        tail_node.next_node = list2

    # 더미 노드의 다음 노드를 반환
    return dummy_node.next_node

print(linked_list_to_list(merge_two_sorted_lists(list_to_linked_list([1, 2, 4]), list_to_linked_list([1, 3, 4])))) # [1, 1, 2, 3, 4, 4]
print(linked_list_to_list(merge_two_sorted_lists(list_to_linked_list([1, 3, 5]), list_to_linked_list([2, 4, 6])))) # [1, 2, 3, 4, 5, 6]
print(linked_list_to_list(merge_two_sorted_lists(list_to_linked_list([1, 2, 3]), list_to_linked_list([4, 5, 6])))) # [1, 2, 3, 4, 5, 6]
print(linked_list_to_list(merge_two_sorted_lists(list_to_linked_list([]), list_to_linked_list([0])))) # [0]
print(linked_list_to_list(merge_two_sorted_lists(list_to_linked_list([]), list_to_linked_list([])))) # []
print(linked_list_to_list(merge_two_sorted_lists(list_to_linked_list([1]), list_to_linked_list([1])))) # [1, 1]