# 기본 구성과 표현
# 모든 트리 문제에서 재사용할 준비 작업(TreeNode 클래스와 리스트 변환 함수)을 만들고
# 재귀의 기저 조건(node is None)을 가장 단순한 형태로 확인한다.
# 앞에서 연결 리스트 문제에서 ListNode와 list를 상호 변환했던 것과 같은 역할이다.

# 문제: 트리 구성, 변환, 기본 집계
# 다음 다섯 가지를 직접 구현한다.

from collections import deque

class TreeNode:
    def __init__(self, value: int = 0, left_node: "TreeNode | None" = None, right_node: "TreeNode | None" = None) -> None:
        self.value = value
        self.left_node = left_node
        self.right_node = right_node


# 1. list에서 tree로
def list_to_tree(values: list[int | None]) -> TreeNode | None:
    # 조건문: values가 비어 있거나 첫 값이 None이면 빈 트리이므로 None 반환
    if not values or values[0] is None:
        return None

    # 루트 노드 생성 (values[0]은 루트이므로 이미 읽은 것으로 처리)
    root = TreeNode(values[0])

    # 아직 자식을 연결하지 않은 노드를 담을 큐 초기화 (루트를 넣고 시작)
    queue = deque([root])

    # values에서 다음에 읽을 위치를 가리키는 인덱스 초기화
    index = 1

    # 반복문: 큐에 노드가 남아 있고 읽을 값이 남아 있는 동안 반복
    while queue and index < len(values):
        # 큐 맨 앞에서 노드를 꺼냄
        node = queue.popleft()

        # 조건문: 읽을 값이 남아 있으면 (인덱스 범위 확인)
        if index < len(values):
            # 왼쪽 자식 값을 읽음
            left_value = values[index]
            # 조건문: 값이 None이 아니면
            if left_value is not None:
                # 노드를 만들어 왼쪽 자식으로 연결하고 큐에 추가
                node.left_node = TreeNode(left_value)
                queue.append(node.left_node)
            # 인덱스를 1 증가
            index += 1

        # 조건문: 읽을 값이 남아 있으면 (인덱스 범위를 다시 확인)
        if index < len(values):
            # 오른쪽 자식 값을 읽음
            right_value = values[index]
            # 조건문: 값이 None이 아니면
            if right_value is not None:
                # 노드를 만들어 오른쪽 자식으로 연결하고 큐에 추가
                node.right_node = TreeNode(right_value)
                queue.append(node.right_node)
            # 인덱스를 1 증가
            index += 1

    # 루트 반환
    return root

# 2. tree에서 list로
def tree_to_list(root: TreeNode | None) -> list[int | None]:
    # 조건문: 루트가 None이면 빈 리스트 반환
    if root is None:
        return []

    # 결과 리스트 초기화
    result = []

    # 큐 초기화 (루트를 넣고 시작)
    queue: deque[TreeNode | None] = deque([root])

    # 반복문: 큐에 원소가 남아 있는 동안 반복
    while queue:
        # 큐 맨 앞에서 원소를 꺼냄
        node = queue.popleft()

        # 조건문: 꺼낸 원소가 None이면
        if node is None:
            # 결과 리스트에 None을 추가 (자식이 없는 자리 표시, None의 자식은 큐에 넣지 않음)
            result.append(None)
        # 그렇지 않으면
        else:
            # 결과 리스트에 노드의 값을 추가
            result.append(node.value)
            # 왼쪽 자식과 오른쪽 자식을 큐에 추가 (자식이 None이어도 자리 표시를 위해 추가)
            queue.append(node.left_node)
            queue.append(node.right_node)

    # 반복문: 결과 리스트의 끝이 None인 동안 마지막 원소를 제거 (표준 형태)
    while result and result[-1] is None:
        result.pop()

    # 결과 반환
    return result

# ------------------ 재귀 버전 (방법 1: setrecursionlimit 적용 상태에서 사용) ------------------
# 재귀 한계에 대한 보충
# values 길이 10,000 기준으로 재귀 한계가 문제가 되는지 판단
    # 예시: [1, None, 2, None, 3, ...]처럼 오른쪽으로만 이어지는 트리
    # 원리: 값 두 개마다 노드가 하나씩 늘어나므로, 길이가 10,000인 values에서 깊이가 약 5,000인 트리가 만들어짐.
    # 문제: 이 경우 기본 재귀 한계(1,000)에서 count_nodes, count_leaves, sum_values가 모두 RecursionError로 실패함.
    # 해결: 두 가지
        # 재귀 한계 늘리기: sys.setrecursionlimit(10000) 등으로 설정. 간단하지만 한계를 지나치게 올리면 인터프리터가 비정상 종료할 수 있음.
        # 반복문으로 바꾸기: 앞에서 배운 DFS처럼 스택을 직접 사용(재귀 한계와 무관). count_nodes를 스택으로 바꾼 버전도 깊이 5,000에서 정상 동작

import sys # 방법 1: 재귀
sys.setrecursionlimit(10000) # 빙법 1: 재귀

# 3. node 개수
def count_nodes(root: TreeNode | None) -> int:
    # --- 방법 1: 재귀 ---
    # 기저 조건: 노드가 None이면 반환할 값
    if root is None:
        return 0

    # 재귀: 왼쪽 서브트리의 노드 수와 오른쪽 서브트리의 노드 수를 구함
    left_count = count_nodes(root.left_node)
    right_count = count_nodes(root.right_node)

    # 현재 노드를 포함한 전체 노드 수 반환
    return 1 + left_count + right_count

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # # 기저 조건: 노드가 None이면 반환할 값
    # if root is None:
    #     return 0

    # # 초기화: 노드 수를 세는 변수, 루트를 담은 스택
    # node_count = 0
    # stack: list[TreeNode] = [root]

    # # 반복: 스택이 비어 있지 않은 동안
    # while stack:
    #     # 스택에서 노드를 꺼냄
    #     node = stack.pop()
    #     # 노드 수 1 증가
    #     node_count += 1
    #     # 왼쪽 자식이 None이 아니면 스택에 추가
    #     if node.left_node is not None:
    #         stack.append(node.left_node)
    #     # 오른쪽 자식이 None이 아니면 스택에 추가
    #     if node.right_node is not None:
    #         stack.append(node.right_node)

    # # 전체 노드 수 반환
    # return node_count

# 4. leave 개수
def count_leaves(root: TreeNode | None) -> int:
    # --- 방법 1: 재귀 ---
    # 기저 조건 1: 노드가 None이면 반환할 값
    if root is None:
        return 0

    # 기저 조건 2: 두 자식이 모두 None이면 리프이므로 반환할 값
    if root.left_node is None and root.right_node is None:
        return 1

    # 재귀: 왼쪽 서브트리의 리프 수와 오른쪽 서브트리의 리프 수를 더해 반환
    return count_leaves(root.left_node) + count_leaves(root.right_node)

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # # 예외 처리: 노드가 None이면 반환할 값
    # if root is None:
    #     return 0

    # # 초기화: 리프 수를 세는 변수, 루트를 담은 스택
    # leaf_count = 0
    # stack: list[TreeNode] = [root]

    # # 반복: 스택이 비어 있지 않은 동안
    # while stack:
    #     # 스택에서 노드를 꺼냄
    #     node = stack.pop()
    #     # 두 자식이 모두 None이면 리프 수 1 증가
    #     if node.left_node is None and node.right_node is None:
    #         leaf_count += 1
    #     # 왼쪽 자식이 None이 아니면 스택에 추가
    #     if node.left_node is not None:
    #         stack.append(node.left_node)
    #     # 오른쪽 자식이 None이 아니면 스택에 추가
    #     if node.right_node is not None:
    #         stack.append(node.right_node)

    # # 전체 리프 수 반환
    # return leaf_count

# 5. value 합계
def sum_values(root: TreeNode | None) -> int:
    # --- 방법 1: 재귀 ---
    # 기저 조건: 노드가 None이면 반환할 값
    if root is None:
        return 0

    # 재귀: 왼쪽 서브트리의 합과 오른쪽 서브트리의 합을 구함
    left_sum = sum_values(root.left_node)
    right_sum = sum_values(root.right_node)

    # 현재 노드의 값과 두 서브트리의 합을 더해 반환
    return root.value + left_sum + right_sum

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # # 예외 처리: 노드가 None이면 반환할 값
    # if root is None:
    #     return 0

    # # 초기화: 값의 합계를 누적하는 변수, 루트를 담은 스택
    # total_sum = 0
    # stack: list[TreeNode] = [root]

    # # 반복: 스택이 비어 있지 않은 동안
    # while stack:
    #     # 스택에서 노드를 꺼냄
    #     node = stack.pop()
    #     # 노드의 값을 합계에 더함
    #     total_sum += node.value
    #     # 왼쪽 자식이 None이 아니면 스택에 추가
    #     if node.left_node is not None:
    #         stack.append(node.left_node)
    #     # 오른쪽 자식이 None이 아니면 스택에 추가
    #     if node.right_node is not None:
    #         stack.append(node.right_node)

    # # 합계 반환
    # return total_sum


test_cases = [
    ([3, 9, 20, None, None, 15, 7], [3, 9, 20, None, None, 15, 7], 5, 3, 54),
    ([1], [1], 1, 1, 1),
    ([], [], 0, 0, 0),
    ([1, None, 2, None, 3], [1, None, 2, None, 3], 3, 1, 6),
    ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], 5, 3, 15),
    ([1, 2, None, 3], [1, 2, None, 3], 3, 1, 6),
    ([1, None, None], [1], 1, 1, 1),
    ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1], [5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1], 10, 5, 60),
]

for values, expected_list, expected_nodes, expected_leaves, expected_sum in test_cases:
    root = list_to_tree(values)
    checks = [
        ("round_trip", tree_to_list(root), expected_list),
        ("count_nodes", count_nodes(root), expected_nodes),
        ("count_leaves", count_leaves(root), expected_leaves),
        ("sum_values", sum_values(root), expected_sum),
    ]
    print(f"values={values}")
    for name, actual, expected in checks:
        status = "PASS" if actual == expected else "FAIL"
        print(f"{status} | {name} | expected={expected} | actual={actual}")
    print("-------------------------------------")

# 한계 테스트: 편향 트리 - 오른쪽 자식만 있는 깊이 5,000 (len(values) = 10,000)
# skewed_values = [1, None] * 5000
# skewed_root = list_to_tree(skewed_values)
# skewed_checks = [
#     ("round_trip", tree_to_list, skewed_values[:-1]),
#     ("count_nodes", count_nodes, 5000),
#     ("count_leaves", count_leaves, 1),
#     ("sum_values", sum_values, 5000),
# ]

# print(f"len = {len(skewed_values)}")
# for name, function, expected in skewed_checks:
#     try:
#         actual = function(skewed_root)
#         status = "PASS" if actual == expected else "FAIL"
#         print(f"{status} | {name} | expected={expected} | actual={actual}")
#     except RecursionError as error:
#         print(f"FAIL | {name} | expected={expected} | RecusionError={error}")
# print("-------------------------------------")