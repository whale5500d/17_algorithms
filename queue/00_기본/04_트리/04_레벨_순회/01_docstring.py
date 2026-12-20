# 트리: 레벨 순회
# 앞에서 푼 `TreeNode`, `list_to_tree`를 그대로 사용한다.
# 앞의 "순회 4종"에서 레벨 순회는 결과를 평탄한 리스트로 반환했다.
# 이번에는 레벨별로 구분하는 방법을 다룬다.

## 문제
# 이진 트리의 `root`가 주어진다. 아래 3가지를 반환하는 함수를 작성한다. 모두 큐(`deque`)를 사용한다.
# 1. `level_order_groups`: 레벨(깊이)별로 노드 값을 묶은 `list[list[int]]`. 위 레벨부터, 같은 레벨은 왼쪽에서 오른쪽 순서이다.
# 2. `right_side_view`: 트리를 오른쪽에서 봤을 때 각 레벨에서 보이는 노드 값. 각 레벨의 가장 오른쪽 노드 값을 위 레벨부터 나열한 `list[int]`이다.
# 3. `min_depth_by_level`: 앞에서 푼 `min_depth`와 같은 값을 반환하되, 레벨 순회로 첫 번째 리프를 만나는 즉시 종료한다.

## 제약
# - `len(values)` ≤ 10,000
# - 노드 값은 -1000 이상 1000 이하
# - 빈 트리(`[]`)는 `level_order_groups = []`, `right_side_view = []`, `min_depth_by_level = 0`
# - 리프의 정의는 앞의 `min_depth`와 같다. 두 자식이 모두 `None`인 노드만 해당한다.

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


# 1. 레벨별 묶음 순회
def level_order_groups(root: TreeNode | None) -> list[list[int]]:
    # 예외 처리: 노드가 None이면 반환할 값
    if root is None:
        return []

    # 초기화: 레벨별 결과를 담을 리스트, 루트를 담은 큐
    groups: list[list[int]] = []
    queue: deque[TreeNode] = deque([root])

    # 반복: 큐가 비어 있지 않은 동안 (한 번의 반복 = 한 레벨 처리)
    while queue:
        # 이번 레벨의 노드 수를 기록 (이 시점의 큐 길이)
        level_size = len(queue)
        # 이번 레벨의 값을 담을 리스트 생성
        level_values: list[int] = []
        # 기록한 노드 수만큼 반복
        for _ in range(level_size):
            # 큐에서 노드를 꺼냄
            node = queue.popleft()
            # 꺼낸 노드의 값을 이번 레벨 리스트에 추가
            level_values.append(node.value)
            # 왼쪽 자식이 None이 아니면 큐에 추가
            if node.left_node is not None:
                queue.append(node.left_node)
            # 오른쪽 자식이 None이 아니면 큐에 추가
            if node.right_node is not None:
                queue.append(node.right_node)
        # 이번 레벨 리스트를 레벨별 결과에 추가
        groups.append(level_values)

    # 결과 반환
    return groups

# 2. 오른쪽에서 본 모습
def right_side_view(root: TreeNode | None) -> list[int]:
    # 예외 처리: 노드가 None이면 반환할 값
    if root is None:
        return []

    # 초기화: 결과를 담을 리스트, 루트를 담은 큐
    visible_values: list[int] = []
    queue: deque[TreeNode] = deque([root])

    # 반복: 큐가 비어 있지 않은 동안 (한 번의 반복 = 한 레벨 처리)
    while queue:
        # 이번 레벨의 노드 수를 기록
        level_size = len(queue)
        # 기록한 노드 수만큼 반복 (index로 레벨 안의 위치를 구분)
        for index in range(level_size):
            # 큐에서 노드를 꺼냄
            node = queue.popleft()
            # 이번 레벨의 마지막 노드이면 값을 결과에 추가
            if index == level_size - 1:
                visible_values.append(node.value)
            # 왼쪽 자식이 None이 아니면 큐에 추가
            if node.left_node is not None:
                queue.append(node.left_node)
            # 오른쪽 자식이 None이 아니면 큐에 추가
            if node.right_node is not None:
                queue.append(node.right_node)

    # 결과 반환
    return visible_values

# 3. 레벨 순회 방식의 최소 깊이
def min_depth_by_level(root: TreeNode | None) -> int:
    # 예외 처리: 노드가 None이면 반환할 값
    if root is None:
        return 0

    # 초기화: 현재 깊이를 기록할 변수, 루트를 담은 큐
    depth = 0
    queue: deque[TreeNode] = deque([root])

    # 반복: 큐가 비어 있지 않은 동안 (한 번의 반복 = 한 레벨 처리)
    while queue:
        # 깊이 1 증가
        depth += 1
        # 이번 레벨의 노드 수를 기록
        level_size = len(queue)
        # 기록한 노드 수만큼 반복
        for _ in range(level_size):
            # 큐에서 노드를 꺼냄
            node = queue.popleft()
            # 두 자식이 모두 None이면 리프이므로 현재 깊이를 즉시 반환 (남은 노드는 확인하지 않음)
            if node.left_node is None and node.right_node is None:
                return depth
            # 왼쪽 자식이 None이 아니면 큐에 추가
            if node.left_node is not None:
                queue.append(node.left_node)
            # 오른쪽 자식이 None이 아니면 큐에 추가
            if node.right_node is not None:
                queue.append(node.right_node)

    # 루트가 있으면 반드시 리프가 존재하므로 위 반복문 안에서 항상 반환됨 (이 줄은 타입 검사기용)
    return depth


test_cases = [
    ([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]], [3, 20, 7], 2),
    ([1], [[1]], [1], 1),
    ([], [], [], 0),
    ([1, None, 2, None, 3], [[1], [2], [3]], [1, 2, 3], 3),
    ([1, 2, 3, 4, 5, 6, 7], [[1], [2, 3], [4, 5, 6, 7]], [1, 3, 7], 3),
    ([1, 2, None, 3], [[1], [2], [3]], [1, 2, 3], 3),
    ([1, 2, 3, None, 5, None, 4], [[1], [2, 3], [5, 4]], [1, 3, 4], 3),
    ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1], [[5], [4, 8], [11, 13, 4], [7, 2, 5, 1]], [5, 8, 4, 1], 3),
]

for values, expected_groups, expected_right_side_view, expected_min_depth in test_cases:
    root = list_to_tree(values)
    checks = [
        ("level_order_groups", level_order_groups(root), expected_groups),
        ("right_side_view", right_side_view(root), expected_right_side_view),
        ("min_depth_by_level", min_depth_by_level(root), expected_min_depth),
    ]
    print(f"values={values}")
    for name, actual, expected in checks:
        status = "PASS" if actual == expected else "FAIL"
        print(f"{status} | {name} | expected={expected} | actual={actual}")
    print("-------------------------------------")