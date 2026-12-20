# 순회 4종
# 전위, 중위, 후위, 레벨 순회를 구현한다.
# DFS(깊이 우선 탐색)의 종류
    # 전위 순회: 현재 노드 -> 왼쪽 서브트리 -> 오른쪽 서브트리 순으로 방문한다. 자식보다 현재 노드를 먼저 처리한다.
    # 중위 순회: 왼쪽 서브트리 -> 현재 노드 -> 오른쪽 서브트리 순서로 방문한다.
    # 후위 순회: 왼쪽 서브트리 -> 오른쪽 서브트리 -> 현재 노드 순서로 방문한다. 자식을 모두 처리한 뒤 현재 노드를 처리한다.
# BFS(너비 우선 탐색)의 종류
    # 레벨 순회: 깊이가 얕은 레벨부터 같은 레벨 내에선 왼쪽 -> 오른쪽 순서로 방문한다.
# TreeNode, list_to_tree를 그대로 사용한다.

# 문제
# 이진 트리의 root가 주어진다. 아래 4가지 순회(traversal, 모든 노드를 정해진 순서로 한 번씩 방문하는 것) 결과를 list[int]로 반환하는 함수를 작성한다.

# 제약
# len(values) <= 10,000
# -1,000 <= 노드 값 <= 1,000 이하
# 빈 트리([])는 4가지 모두 []를 반환한다.
# 입력은 list_to_tree(values)로 만든다.

class TreeNode:
    def __init__(self, value: int=0, left_node: "TreeNode | None" = None, right_node: "TreeNode | None" = None) -> None:
        self.value = value
        self.left_node = left_node
        self.right_node = right_node

from collections import deque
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
            left_node = values[index]
            # 조건문: 값이 None이 아니면
            if left_node is not None:
                # 노드를 만들어 왼쪽 자식으로 연결하고 큐에 추가
                node.left_node = TreeNode(left_node)
                queue.append(node.left_node)
            # 인덱스를 1 증가
            index += 1

        # 조건문: 읽을 값이 남아 있으면 (인덱스 범위를 다시 확인)
        if index < len(values):
            # 오른쪽 자식 값을 읽음
            right_node = values[index]
            # 조건문: 값이 None이 아니면
            if right_node is not None:
                # 노드를 만들어 오른쪽 자식으로 연결하고 큐에 추가
                node.right_node = TreeNode(right_node)
                queue.append(node.right_node)
            # 인덱스를 1 증가
            index += 1

    # 루트 반환
    return root

import sys
sys.setrecursionlimit(10000)

def preorder_traversal(root: TreeNode | None) -> list[int]:
    # --- 방법 1: 재귀 ---
    # 기저 조건: 노드가 None이면 반환할 값
    if root is None:
        return []

    # 재귀: 왼쪽 서브트리의 전위 순회 결과와 오른쪽 서브트리의 전위 순회 결과를 구함
    left_result = preorder_traversal(root.left_node)
    right_result = preorder_traversal(root.right_node)

    # 순서: 현재 노드 값 → 왼쪽 결과 → 오른쪽 결과를 이어 붙여 반환
    return [root.value] + left_result + right_result

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 예외 처리: 노드가 None이면 반환할 값
    # if root is None:
    #     return []

    # # 초기화: 결과를 담을 리스트, 루트를 담은 스택
    # result = []
    # stack: list[TreeNode] = [root]

    # # 반복: 스택이 비어 있지 않은 동안
    # while stack:
    #     # 스택에서 노드를 꺼냄
    #     node = stack.pop()
    #     # 꺼낸 노드의 값을 결과에 추가
    #     result.append(node.value)
    #     # 스택은 나중에 넣은 것이 먼저 나오므로, 왼쪽을 먼저 처리하려면 어느 자식을 먼저 넣어야 하는지 결정
    #     # 오른쪽 자식이 None이 아니면 스택에 추가 (순서 확인)
    #     if node.right_node is not None:
    #         stack.append(node.right_node)
    #     # 왼쪽 자식이 None이 아니면 스택에 추가 (순서 확인)
    #     if node.left_node is not None:
    #         stack.append(node.left_node)

    # # 결과 반환
    # return result

def inorder_traversal(root: TreeNode | None) -> list[int]:
    # --- 방법 1: 재귀 ---
    # 기저 조건: 노드가 None이면 반환할 값
    if root is None:
        return []

    # 재귀: 왼쪽 서브트리의 중위 순회 결과와 오른쪽 서브트리의 중위 순회 결과를 구함
    left_result = inorder_traversal(root.left_node)
    right_result = inorder_traversal(root.right_node)

    # 순서: 왼쪽 결과 → 현재 노드 값 → 오른쪽 결과를 이어 붙여 반환
    return left_result + [root.value] + right_result

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # # 초기화: 결과를 담을 리스트, 빈 스택, 현재 위치를 가리키는 변수(루트부터 시작)
    # result = []
    # stack = []
    # current_node = root

    # # 반복: 현재 위치가 None이 아니거나 스택이 비어 있지 않은 동안
    # while current_node is not None or stack:
    #     # 1단계: 현재 위치가 None이 아닌 동안 왼쪽 끝까지 내려가며, 지나친 노드를 스택에 추가
    #     while current_node is not None:
    #         stack.append(current_node)
    #         current_node = current_node.left_node
    #     # 2단계: 스택에서 노드를 꺼내 값을 결과에 추가 (왼쪽 끝 노드 또는 왼쪽을 모두 끝낸 노드)
    #     node = stack.pop()
    #     result.append(node.value)
    #     # 3단계: 현재 위치를 꺼낸 노드의 오른쪽 자식으로 이동
    #     current_node = node.right_node

    # # 결과 반환
    # return result

def postorder_traversal(root: TreeNode | None) -> list[int]:
    # --- 방법 1: 재귀 ---
    # 기저 조건: 노드가 None이면 반환할 값
    if root is None:
        return []

    # 재귀: 왼쪽 서브트리의 후위 순회 결과와 오른쪽 서브트리의 후위 순회 결과를 구함
    left_result = postorder_traversal(root.left_node)
    right_result = postorder_traversal(root.right_node)

    # 순서: 왼쪽 결과 → 오른쪽 결과 → 현재 노드 값을 이어 붙여 반환
    return left_result + right_result + [root.value]

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 아이디어: 후위 순회(왼쪽 → 오른쪽 → 루트)의 역순은 (루트 → 오른쪽 → 왼쪽)이다.
    # 이는 전위 순회에서 왼쪽과 오른쪽 처리 순서만 바꾼 것과 같다.

    # 예외 처리: 노드가 None이면 반환할 값
    # if root is None:
    #     return []

    # # 초기화: 결과를 담을 리스트, 루트를 담은 스택
    # result = []
    # stack: list[TreeNode] = [root]

    # # 반복: 스택이 비어 있지 않은 동안
    # while stack:
    #     # 스택에서 노드를 꺼냄
    #     node = stack.pop()
    #     # 꺼낸 노드의 값을 결과에 추가
    #     result.append(node)
    #     # 왼쪽 자식이 None이 아니면 스택에 추가
    #     if node.left_node is not None:
    #         stack.append(node.left_node)
    #     # 오른쪽 자식이 None이 아니면 스택에 추가
    #     if node.right_node is not None:
    #         stack.append(node.right_node)
    #     # (전위 방법 2와 비교해 어느 자식을 먼저 넣는지 확인)

    # # 결과 뒤집기 후 반환
    # return result

from collections import deque
def level_order_traversal(root: TreeNode | None) -> list[int]:
    # 예외 처리: 노드가 None이면 반환할 값
    if root is None:
        return []

    # 초기화: 결과를 담을 리스트, 루트를 담은 큐
    result = []
    queue: deque[TreeNode] = deque([root])

    # 반복: 큐가 비어 있지 않은 동안
    while queue:
        # 큐에서 노드를 꺼냄 (큐의 앞에서 꺼내야 하는 이유 확인)
        node = queue.popleft()
        # 꺼낸 노드의 값을 결과에 추가
        result.append(node.value)
        # 왼쪽 자식이 None이 아니면 큐에 추가
        if node.left_node is not None:
            queue.append(node.left_node)
        # 오른쪽 자식이 None이 아니면 큐에 추가
        if node.right_node is not None:
            queue.append(node.right_node)

    # 결과 반환
    return result

test_cases= [
    ([3,9,20,None,None,15,7], [3,9,20,15,7], [9,3,15,20,7], [9,15,7,20,3], [3,9,20,15,7]),
    ([1], [1], [1], [1], [1]),
    ([], [], [], [], []),
    ([1,None,2,3], [1,2,3], [1,3,2], [3,2,1], [1,2,3]),
    ([1,2,3,4,5,6,7], [1,2,4,5,3,6,7], [4,2,5,1,6,3,7], [4,5,2,6,7,3,1], [1,2,3,4,5,6,7]),
    ([1,2,None,3], [1,2,3], [3,2,1], [3,2,1], [1,2,3]),
    ([5,4,8,11,None,13,4,7,2,None,None,5,1], [5,4,11,7,2,8,13,4,5,1], [7,11,2,4,5,13,8,5,4,1], [7,2,11,4,13,5,1,4,8,5], [5,4,8,11,13,4,7,2,5,1]),
    ([4,2,6,1,3,5,7], [4,2,1,3,6,5,7], [1,2,3,4,5,6,7], [1,3,2,5,7,6,4], [4,2,6,1,3,5,7]),
]

for values, expected_preorder, expected_inorder, expected_postorder, expected_level_order in test_cases:
    root = list_to_tree(values)
    checks = [
        ("expected_preorder", preorder_traversal(root), expected_preorder),
        ("expected_inorder", inorder_traversal(root), expected_inorder),
        ("expected_postorder", postorder_traversal(root), expected_postorder),
        ("expected_level_order", level_order_traversal(root), expected_level_order),
    ]
    print(f"values={values}")
    for name, actual, expected in checks:
        status = "PASS" if actual == expected else "FAIL"
        print(f"{status} | {name} | expected={expected} | actual={actual}")
    print("-------------------------------------")

# 한계 테스트: 편향 트리 - 오른쪽 자식만 있는 깊이 5,000 (len(values) = 10,000)
skewed_values = [1, None] * 5000
skewed_root = list_to_tree(skewed_values)
skewed_expected = [1] * 5000

skewed_checks = [
    ("preorder_traversal", preorder_traversal),
    ("inorder_traversal", inorder_traversal),
    ("postorder_traversal", postorder_traversal),
    ("level_order_traversal", level_order_traversal),
]

print(f"skewed tree depth=5000 (len(values)={len(skewed_values)})")
for name, function in skewed_checks:
    try:
        actual = function(skewed_root)
        status = "PASS" if actual == skewed_expected else "FAIL"
        print(f"{status} | {name} | expected_len={len(skewed_expected)} | actual_len={len(actual)}")
    except RecursionError as error:
        print(f"FAIL | {name} | RecursionError: {error}")
print("-------------------------------------")