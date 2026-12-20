# 높이와 깊이

# 문제
# 이진 트리 root가 주어진다. 아래 3가지를 반환하는 함수를 작성한다.
# 깊이와 높이는 문제마다 정의가 다르므로 이 문제에서는 노드 개수 기준으로 고정한다.
# 루트 1개만 있는 트리의 값은 1이고, 빈 트리는 0이다.
# max_depth: 루트에서 가장 먼 리프 (leaf, 자식이 없는 노드)까지의 노드 수(최대 깊이)
# min_depth: 루트에서 가장 가까운 리프까지의 노드 수 (최소 깊이)
# is_balanced: 모든 노드에서 왼쪽 서브트리와 오른쪽 서브트리의 최대 깊이 차이가 1 이하면 True, 아니면 False (균형 이진 트리 여부)

# 제약
# len(values) <= 10,000
# -1,000 <= 노드 값 <= 1,000
# 빈 트리([])는 max_depth = 0, min_depth = 0, is_balanced = True
# 리프는 왼쪽 자식과 오른쪽 자식이 모두 None인 노드만 해당한다. 자식이 한쪽에만 있는 노드는 리프가 아니다.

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
sys.setrecursionlimit(10_000)

# 1. 최대 깊이
def max_depth(root: TreeNode | None) -> int:
    # --- 방법 1: 재귀 ---
    # # 기저 조건: 노드가 None이면 반환할 값
    # if root is None:
    #     return 0

    # # 재귀: 왼쪽 서브트리의 최대 깊이와 오른쪽 서브트리의 최대 깊이를 구함
    # left_result = max_depth(root.left_node)
    # right_result = max_depth(root.right_node)

    # # 현재 노드를 포함해 둘 중 큰 값에 1을 더해 반환
    # return max(left_result, right_result) + 1

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 예외 처리: 노드가 None이면 반환할 값
    if root is None:
        return 0

    # 초기화: 최대 깊이를 기록할 변수, (노드, 그 노드의 깊이) 쌍을 담은 스택 (루트의 깊이는 1)
    deepest_depth = 0
    stack: list[tuple[TreeNode, int]] = [(root, 1)]

    # 반복: 스택이 비어 있지 않은 동안
    while stack:
        # 스택에서 (노드, 깊이)를 꺼냄
        node, current_depth = stack.pop()
        # 최대 깊이를 현재 깊이와 비교해 갱신
        deepest_depth = max(deepest_depth, current_depth)
        # 왼쪽 자식이 None이 아니면 (왼쪽 자식, 깊이 + 1)을 스택에 추가
        if node.left_node is not None:
            stack.append((node.left_node, current_depth+1))
        # 오른쪽 자식이 None이 아니면 (오른쪽 자식, 깊이 + 1)을 스택에 추가
        if node.right_node is not None:
            stack.append((node.right_node, current_depth+1))

    # 최대 깊이 반환
    return deepest_depth

# 2. 최소 깊이
def min_depth(root: TreeNode | None) -> int:
    # --- 방법 1: 재귀 ---
    # # 기저 조건 1: 노드가 None이면 반환할 값
    # if root is None:
    #     return 0

    # # 기저 조건 2: 왼쪽 자식이 None이면, 오른쪽 서브트리로만 내려가야 함 (이 노드는 리프가 아님)
    # if root.left_node is None:
    #     right_result = min_depth(root.right_node)
    #     return right_result + 1

    # # 기저 조건 3: 오른쪽 자식이 None이면, 왼쪽 서브트리로만 내려가야 함 (이 노드는 리프가 아님)
    # if root.right_node is None:
    #     left_result = min_depth(root.left_node)
    #     return left_result + 1

    # # 재귀: 두 자식이 모두 있으면 두 서브트리의 최소 깊이 중 작은 값에 1을 더해 반환
    # left_result = min_depth(root.left_node)
    # right_result = min_depth(root.right_node)

    # return min(left_result, right_result) + 1

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 예외 처리: 노드가 None이면 반환할 값
    if root is None:
        return 0

    # 초기화: 최소 깊이를 기록할 변수 (아직 리프를 못 찾은 상태를 어떻게 표현할지 결정), (노드, 깊이) 쌍을 담은 스택
    shallowest_depth = float("inf")
    stack: list[tuple[TreeNode, int]] = [(root, 1)]

    # 반복: 스택이 비어 있지 않은 동안
    while stack:
        # 스택에서 (노드, 깊이)를 꺼냄
        node, current_depth = stack.pop()
        # 두 자식이 모두 None이면 리프이므로 최소 깊이를 현재 깊이와 비교해 갱신
        if node.left_node is None and node.right_node is None:
            shallowest_depth = min(shallowest_depth, current_depth)
        # 왼쪽 자식이 None이 아니면 (왼쪽 자식, 깊이 + 1)을 스택에 추가
        if node.left_node is not None:
            stack.append((node.left_node, current_depth+1))
        # 오른쪽 자식이 None이 아니면 (오른쪽 자식, 깊이 + 1)을 스택에 추가
        if node.right_node is not None:
            stack.append((node.right_node , current_depth+1))

    # 최소 깊이 반환
    return int(shallowest_depth)

# 3. 균형 이진 트리 여부
def is_balanced(root: TreeNode | None) -> bool:
    # --- 방법 1: 재귀 ---
    # 아이디어: 서브트리의 높이를 반환하되, 이미 불균형이 발견되면 특별한 값(예: -1)을 반환해 위로 전달
    #           (한 번의 순회로 높이 계산과 균형 판단을 함께 수행, 같은 서브트리를 반복 계산하지 않음)

    # def get_height(node: TreeNode | None) -> int:
    #     # 기저 조건: 노드가 None이면 반환할 높이
    #     if node is None:
    #         return 0

    #     # 재귀: 왼쪽 서브트리의 높이와 오른쪽 서브트리의 높이를 구함
    #     left_height = get_height(node.left_node)
    #     right_height = get_height(node.right_node)

    #     # 왼쪽 또는 오른쪽 결과가 이미 불균형이면 불균형 값을 그대로 반환
    #     if left_height == -1 or right_height == -1:
    #         return -1

    #     # 두 높이의 차이가 1을 초과하면 불균형 값을 반환
    #     if abs(left_height - right_height) > 1:
    #         return -1

    #     # 그렇지 않으면 현재 노드의 높이(둘 중 큰 값 + 1)를 반환
    #     return max(left_height, right_height) + 1

    # # 최종: 루트의 결과가 불균형 값이 아니면 True, 맞으면 False
    # return get_height(root) != -1

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 아이디어: 자식의 높이가 먼저 계산되어야 부모의 높이를 구할 수 있음 (후위 순회와 같은 순서)
    #           앞에서 배운 후위 순회 방법 2처럼, 노드를 방문한 순서를 기록한 뒤 뒤에서부터 처리

    # 예외 처리: 노드가 None이면 반환할 값
    if root is None:
        return True

    # 1단계: 스택으로 모든 노드를 방문하며 방문 순서를 리스트에 기록 (루트가 맨 앞, 자식은 반드시 부모보다 뒤)
    visit_order: list[TreeNode] = []
    stack: list[TreeNode] = [root]
    while stack:
        node = stack.pop()
        visit_order.append(node)
        if node.left_node is not None:
            stack.append(node.left_node)
        if node.right_node is not None:
            stack.append(node.right_node)

    # 2단계: 기록한 리스트를 뒤에서부터 처리 (자식이 부모보다 먼저 처리됨)
    #   각 노드의 높이를 저장할 딕셔너리(dict)를 사용 (키는 노드 객체)
    height_by_node: dict[TreeNode, int] = {}
    for node in reversed(visit_order):    
        # 왼쪽 자식이 있으면 저장된 높이를, 없으면 0을 가져옴
        left_height = 0
        if node.left_node is not None:
            left_height = height_by_node[node.left_node]
        # 오른쪽 자식도 같은 방식으로 가져옴
        right_height = 0
        if node.right_node is not None:
            right_height = height_by_node[node.right_node]
        # 두 높이의 차이가 1을 초과하면 False 반환
        if abs(left_height - right_height) > 1:
            return False
        # 현재 노드의 높이(둘 중 큰 값 + 1)를 딕셔너리에 저장
        height_by_node[node] = max(left_height, right_height) + 1

    # 모든 노드를 통과하면 True 반환
    return True


test_cases = [
    ([3, 9, 20, None, None, 15, 7], 3, 2, True),
    ([1], 1, 1, True),
    ([], 0, 0, True),
    ([1, None, 2], 2, 2, True),
    ([1, 2, 3, 4, 5, 6, 7], 3, 3, True),
    ([1, None, 2, None, 3], 3, 3, False),
    ([1, 2, 2, 3, 3, None, None, 4, 4], 4, 2, False),
    ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1], 4, 3, False),
]

for values, expected_max_depth, expected_min_depth, expected_is_balanced in test_cases:
    root = list_to_tree(values)
    checks = [
        ("max_depth", max_depth(root), expected_max_depth),
        ("min_depth", min_depth(root), expected_min_depth),
        ("is_balanced", is_balanced(root), expected_is_balanced),
    ]
    print(f"values={values}")
    for name, actual, expected in checks:
        status = "PASS" if actual == expected else "FAIL"
        print(f"{status} | {name} | expected={expected} | actual={actual}")
    print("-------------------------------------")

# 한계 테스트: 편향 트리 - 오른쪽 자식만 있는 깊이 5,000 (len(values) = 10,000)
skewed_values = [1, None] * 5000
skewed_root = list_to_tree(skewed_values)

skewed_checks = [
    ("max_depth", max_depth, 5000),
    ("min_depth", min_depth, 5000),
    ("is_balanced", is_balanced, False),
]

print(f"skewed tree depth=5000 (len(values)={len(skewed_values)})")
for name, function, expected in skewed_checks:
    try:
        actual = function(skewed_root)
        status = "PASS" if actual == expected else "FAIL"
        print(f"{status} | {name} | expected={expected} | actual={actual}")
    except RecursionError as error:
        print(f"FAIL | {name} | RecursionError: {error}")
print("-------------------------------------")