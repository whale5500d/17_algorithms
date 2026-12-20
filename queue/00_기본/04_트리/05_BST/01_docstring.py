# 트리: 이진 탐색 트리 (BST)

# 문제
# 이진 탐색 트리 (BST, binary search tree)는 모든 노드에서 왼쪽 서브트리의 모든 값이 노드 값보다 작고, 오른쪽 서브트리의 모든 값이 노드 값보다 큰 이진 트리다.
# 서브트리 전체에 적용되는 조건이며, 자식 노드 하나와의 관계만을 뜻하지 않는다.
# 같은 값이 두 번 나오는 트리는 BST가 아니다 (값은 중복 없음).

# 제약
# len(values) ≤ 10,000
# 노드 값은 -1000 이상 1000 이하이고, 함수 2~4의 입력 트리는 값이 중복되지 않는다.
# is_valid_bst의 빈 트리([])는 True
# contains_value의 빈 트리는 False
# insert_value의 결과는 tree_to_list(insert_value(...))로 비교한다.

class TreeNode:
    def __init__(self, value: int=0, left_node: "TreeNode | None" = None, right_node: "TreeNode | None" = None) -> None:
        self.value = value
        self.left_node = left_node
        self.right_node = right_node

# list에서 tree로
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

# tree에서 list로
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

# 1. BST 유효성 검사
# root가 BST이면 True, 아니면 False
def is_valid_bst(root: TreeNode | None) -> bool:
    # --- 방법 1: 재귀 ---
    # 아이디어: 각 노드가 가져야 하는 값의 범위(하한 < 값 < 상한)를 아래로 내려 보냄
    #           왼쪽으로 내려가면 상한이 현재 노드 값으로 좁아지고, 오른쪽으로 내려가면 하한이 현재 노드 값으로 좁아짐

    # # 보조 함수: 노드, 하한, 상한을 매개변수로 받음
    # def check_range(node: TreeNode | None, lower_bound: float, upper_bound: float) -> bool:
    #     # 기저 조건: 노드가 None이면 반환할 값
    #     if node is None:
    #         return True
        
    #     # 현재 노드 값이 (하한, 상한) 범위를 벗어나면 반환할 값 (경계값과 같을 때를 어떻게 처리할지 확인: 중복은 BST가 아님)
    #     # (경계값과 같으면 중복이므로 벗어난 것으로 처리)
    #     if not (lower_bound < node.value < upper_bound):
    #         return False
        
    #     # 재귀: 왼쪽 서브트리는 (하한, 현재 노드 값), 오른쪽 서브트리는 (현재 노드 값, 상한)으로 검사
    #     left_valid = check_range(node.left_node, lower_bound, node.value)
    #     right_valid = check_range(node.right_node, node.value, upper_bound)

    #     # 두 결과가 모두 참이어야 참
    #     return left_valid and right_valid

    # # 최종: 루트는 범위 제한이 없으므로 하한과 상한을 어떻게 시작할지 결정 (무한대 표현 방법 확인)
    # # 하한은 음의 무한대, 상한은 양의 무한대로 시작
    # return check_range(root, float("-inf"), float("inf"))

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 예외 처리: 노드가 None이면 반환할 값
    if root is None:
        return True

    # 초기화: (노드, 하한, 상한) 3개 묶음을 담은 스택, 루트는 범위 제한 없음
    stack: list[tuple[TreeNode, float, float]] = [(root, float("-inf"), float("inf"))]

    # 반복: 스택이 비어 있지 않은 동안
    while stack:
        # 스택에서 (노드, 하한, 상한)을 꺼냄
        node, lower_bound, upper_bound = stack.pop()
        
        # 현재 노드 값이 (하한, 상한) 범위를 벗어나면 즉시 반환
        if not (lower_bound < node.value < upper_bound):
            return False
        # 왼쪽 자식이 None이 아니면 (왼쪽 자식, 하한, 현재 노드 값)을 스택에 추가
        if node.left_node is not None:
            stack.append((node.left_node, lower_bound, node.value))
        # 오른쪽 자식이 None이 아니면 (오른쪽 자식, 현재 노드 값, 상한)을 스택에 추가
        if node.right_node is not None:
            stack.append((node.right_node, node.value, upper_bound))

    # 모든 노드를 통과하면 반환할 값
    return True

# 2. BST 값 탐색
# BST에 target이 있으면 True. 입력은 항상 유효한 BST이다.
def contains_value(root: TreeNode | None, target: int) -> bool:
    # --- 방법 1: 재귀 ---
    # # 기저 조건 1: 노드가 None이면 반환할 값
    # if root is None:
    #     return False

    # # 기저 조건 2: 현재 노드 값이 target과 같으면 반환할 값
    # if root.value == target:
    #     return True

    # # 재귀: target이 현재 노드 값보다 작으면 왼쪽 서브트리만, 크면 오른쪽 서브트리만 탐색 (반대쪽은 탐색하지 않음)
    # if target < root.value:
    #     left_value = contains_value(root.left_node, target)
    #     return left_value
    # right_value = contains_value(root.right_node, target)
    # return right_value

    # --- 방법 2: 반복문 (재귀 한도 무관) ---
    # 초기화: 현재 위치를 가리키는 변수 (루트부터 시작)
    current_node = root

    # 반복: 현재 위치가 None이 아닌 동안
    while current_node is not None:
        # 현재 노드 값이 target과 같으면 반환할 값
        if current_node.value == target:
            return True
        # target이 현재 노드 값보다 작으면 현재 위치를 왼쪽 자식으로 이동
        if target < current_node.value:
            current_node = current_node.left_node
        # 그렇지 않으면 현재 위치를 오른쪽 자식으로 이동
        else:
            current_node = current_node.right_node

    # 반복문이 끝났다면(현재 위치가 None) 반환할 값
    return False

# 3. BST 값 삽입
# BST에 new_value를 삽입하고 루트를 반환.
# 입력은 항상 유효한 BST이고 new_value는 트리에 없다.
# 빈 트리에 삽입하면 새 노드가 루트이다.
def insert_value(root: TreeNode | None, new_value: int) -> TreeNode | None:
    # --- 방법 1: 재귀 ---
    # # 기저 조건: 노드가 None이면 new_value를 가진 새 노드를 만들어 반환 (빈 트리 삽입도 여기서 처리됨)
    # if root is None:
    #     return TreeNode(new_value)

    # # 재귀: new_value가 현재 노드 값보다 작으면 왼쪽 서브트리에 삽입한 결과를 왼쪽 자식으로 다시 연결
    # #       크면 오른쪽 서브트리에 삽입한 결과를 오른쪽 자식으로 다시 연결
    # if new_value < root.value:
    #     root.left_node = insert_value(root.left_node, new_value)
    # else:
    #     root.right_node = insert_value(root.right_node, new_value)

    # # 현재 노드(루트)를 반환
    # return root

    # --- 방법 2: 반복문 (재귀 한도 무관) ---
    # 초기화: new_value를 가진 새 노드 생성
    new_node = TreeNode(new_value)

    # 예외 처리: 루트가 None이면 반환할 값 (새 노드가 곧 루트)
    if root is None:
        return new_node

    # 초기화: 현재 위치를 가리키는 변수 (루트부터 시작)
    current_node = root

    # 반복: (새 노드를 붙일 자리를 찾을 때까지)
    while True:
        # new_value가 현재 노드 값보다 작으면
        if new_value < current_node.value:
            # 왼쪽 자식이 None이면 새 노드를 왼쪽 자식으로 연결하고 반복 종료
            if current_node.left_node is None:
                current_node.left_node = new_node
                break
            # 아니면 현재 위치를 왼쪽 자식으로 이동
            else:
                current_node = current_node.left_node
        # 그렇지 않으면
        else:
            # 오른쪽 자식이 None이면 새 노드를 오른쪽 자식으로 연결하고 반복 종료
            if current_node.right_node is None:
                current_node.right_node = new_node
                break
            # 아니면 현재 위치를 오른쪽 자식으로 이동
            else:
                current_node = current_node.right_node

    # 루트를 반환
    return root

# 4. BST에서 k번째로 작은 값
# BST에서 k번째로 작은 값 (k는 1부터 시작, 1 ≤ k ≤ 노드 수).
# 입력은 항상 유효한 BST이다.
def kth_smallest(root: TreeNode | None, k: int) -> int:
    # --- 방법 1: 재귀 ---
    # 아이디어: BST의 중위 순회 결과는 오름차순이므로 k번째 값은 결과의 (k - 1)번째 위치

    # # 보조 함수: 중위 순회 결과를 리스트로 반환
    # def inorder_values(node: TreeNode | None) -> list[int]:
    #     # 기저 조건: 노드가 None이면 반환할 값
    #     if node is None:
    #         return []
    #     # 순서: 왼쪽 결과 → 현재 노드 값 → 오른쪽 결과를 이어 붙여 반환
    #     left_values = inorder_values(node.left_node)
    #     right_values = inorder_values(node.right_node)
    #     return left_values + [node.value] + right_values

    # # 결과 리스트에서 k번째 값을 반환
    # return inorder_values(root)[k-1]

    # --- 방법 2: 반복문 + 명시적 스택 (재귀 한도 무관) ---
    # 아이디어: 앞에서 배운 중위 순회 방법 2에서 k번째 노드를 방문하는 순간 값을 반환 (나머지는 방문하지 않음)

    # 초기화: 빈 스택, 현재 위치를 가리키는 변수(루트부터 시작), 방문한 노드 수
    stack: list[TreeNode] = []
    current_node = root
    visited_count = 0

    # 반복: 현재 위치가 None이 아니거나 스택이 비어 있지 않은 동안
    while current_node is not None or stack:
        # 1단계: 현재 위치가 None이 아닌 동안 왼쪽 끝까지 내려가며, 지나친 노드를 스택에 추가
        while current_node is not None:
            stack.append(current_node)
            current_node = current_node.left_node
        # 2단계: 스택에서 노드를 꺼내고, 방문한 노드 수를 1 증가
        node = stack.pop()
        visited_count += 1
        # 3단계: 방문한 노드 수가 k이면 그 노드의 값을 반환
        if visited_count == k:
            return node.value
        # 4단계: 현재 위치를 꺼낸 노드의 오른쪽 자식으로 이동
        current_node = node.right_node

    # (입력이 항상 유효하므로 반복문 안에서 반드시 반환됨. 타입 검사기용 반환값 결정)
    return -1


is_valid_bst_cases = [
    ([2, 1, 3], True),
    ([5, 1, 4, None, None, 3, 6], False),
    ([5, 4, 6, None, None, 3, 7], False),
    ([], True),
    ([1], True),
    ([1, 1], False),
    ([4, 2, 7, 1, 3, 5, 8], True),
    ([1, None, 2, None, 3], True),
    ([10, 5, 15, None, None, 6, 20], False),
]

contains_value_cases = [
    ([4, 2, 7, 1, 3], 3, True),
    ([4, 2, 7, 1, 3], 5, False),
    ([4, 2, 7, 1, 3], 7, True),
    ([4, 2, 7, 1, 3], 0, False),
    ([4, 2, 7, 1, 3], 4, True),
    ([], 1, False),
]

insert_value_cases = [
    ([4, 2, 7, 1, 3], 5, [4, 2, 7, 1, 3, 5]),
    ([4, 2, 7, 1, 3], 6, [4, 2, 7, 1, 3, 6]),
    ([4, 2, 7, 1, 3], 0, [4, 2, 7, 1, 3, None, None, 0]),
    ([4, 2, 7, 1, 3], 8, [4, 2, 7, 1, 3, None, 8]),
    ([], 5, [5]),
    ([1], 2, [1, None, 2]),
    ([2], 1, [2, 1]),
]

kth_smallest_cases = [
    ([3, 1, 4, None, 2], 1, 1),
    ([3, 1, 4, None, 2], 3, 3),
    ([5, 3, 6, 2, 4, None, None, 1], 3, 3),
    ([5, 3, 6, 2, 4, None, None, 1], 6, 6),
    ([1], 1, 1),
    ([4, 2, 7, 1, 3], 5, 7),
]

print("[is_valid_bst]")
for values, expected in is_valid_bst_cases:
    actual = is_valid_bst(list_to_tree(values))
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | values={values} | expected={expected} | actual={actual}")

print("[contains_value]")
for values, target, expected in contains_value_cases:
    actual = contains_value(list_to_tree(values), target)
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | values={values} | target={target} | expected={expected} | actual={actual}")

print("[insert_value]")
for values, new_value, expected in insert_value_cases:
    actual = tree_to_list(insert_value(list_to_tree(values), new_value))
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | values={values} | new_value={new_value} | expected={expected} | actual={actual}")

print("[kth_smallest]")
for values, k, expected in kth_smallest_cases:
    actual = kth_smallest(list_to_tree(values), k)
    status = "PASS" if actual == expected else "FAIL"
    print(f"{status} | values={values} | k={k} | expected={expected} | actual={actual}")

# 한계 테스트: 오름차순 편향 BST - 값 -1000부터 1000까지 오른쪽 자식으로만 이어진 깊이 2,001 (len(values) = 4,002)
#   is_valid_bst(편향 트리) = True
#   contains_value(편향 트리, 1000) = True
#   insert_value: -1000부터 999까지(2,000개) 편향 트리에 1000을 삽입한 뒤, contains_value(결과, 1000) = True
#   kth_smallest(편향 트리, 2001) = 1000
# (값 범위 제약상 중복 없는 BST의 최대 깊이는 2,001. 이 깊이도 기본 재귀 한도를 넘음)