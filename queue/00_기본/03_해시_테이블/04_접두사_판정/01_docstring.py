# 접두사(prefix) 판정
# 같은 문제를 해시 방식과 정렬 방식 두 가지로 풀어 보고, 문자열 슬라이싱의 범위 설정(off-by-one)을 확인한다.

# 문제: 전화번호 목록
# 전화번호를 담은 문자열 리스트 phone_numbers가 주어진다.
# 한 번호가 다른 번호의 접두사(prefix, 앞부분)인 경우가 하나라도 있으면 False, 없으면 True를 반환한다.
# 예시: "119"는 "1195524421"의 접두사다.

# 제약
# 1 <= len(phone_numbers) <= 100,000
# 각 번호의 길이는 1 이상 20 이하이고, 숫자 문자("0"부터 "9")로만 구성된다. 맨 앞이 "0"일 수 있다.
# 같은 번호가 두 번 이상 들어오지 않는다.

# 확인할 점
# 모든 쌍을 startswith로 비교하는 이중 반복문은 비교 횟수가 N(N-1)이다.N이 100,000일 때 약 100억 번이다. 제약 조건 -> 허용 복잡도 역산으로 한계를 계산한다.
# 풀이는 두 가지 방식으로 작성한다.
#   - 방식 1(해시): 모든 번호를 set에 넣고, 각 번호에서 자기 자신을 제외한 모든 접두사가 set에 있는지 조회한다.
#   - 방식 2(정렬): 번호를 문자열 사전순으로 정렬한 뒤 인접한 두 번호만 비교한다. 접두사 관계가 있으면 사전순으로 바로 다음에 위치하는 이유를 설명할 수 있어야 한다.
# 방식 1에서 접두사의 길이 범위를 정해야 한다. 길이가 번호 전체와 같은 접두사는 자기 자신이므로 제외해야 한다. 슬라이싱 phone_number[:length]에서 length의 시작과 끝 값을 어떻게 잡을지 직접 추적해서 정한다. 앞에서 정리한 실수 목록의 off-by-one 유형이 반복되기 쉬운 지점이다.
# 두 방식의 시간 복잡도를 번호 수 N과 번호 길이 L로 표현해서 비교한다. 방식 1은 번호 하나에서 접두사를 만드는 슬라이싱 비용이 L에 어떻게 의존하는지 계산한다.
# 번호는 문자열로 비교한다. "012"를 int로 변환하면 앞의 0이 사라져서 접두사 관계가 바뀐다.

# 시간 복잡도: O(N * L^2)
# 이 문제의 L은 최대 20이므로 L^2는 400이다. N이 100,000이면 4천만 단위의 연산이다.
# 제약 안에서 충분히 통과한다.
def solution_by_hash(phone_numbers: list[str]) -> bool:
    # 방식 1: 모든 번호를 set에 저장한 뒤, 각 번호의 접두사가 set에 있는지 조회

    # 모든 번호를 저장할 set 생성
    phone_number_set = set(phone_numbers)

    # 반복문: 번호를 순서대로 순회
    for phone_number in phone_numbers:
        # 반복문: 접두사 길이를 정하여 순회 (번호 전체는 자기 자신이므로 제외, 길이 범위 주의)
        for prefix_length in range(1, len(phone_number)):
            # 번호의 앞에서 접두사 길이만큼 잘라 접두사 생성 (슬라이싱)
            prefix = phone_number[:prefix_length]

            # 조건문: 접두사가 set에 있으면
            if prefix in phone_number_set:
                # 다른 번호의 접두사가 존재하므로 False 반환
                return False

    # 반복문 종료 후: 접두사 관계가 없으므로 True 반환
    return True

# 시간 복잡도: O(N * L * log N)
# 방식 2는 400만 단위(100,000 * 20 * 17)의 연산이다.
# L이 훨씬 커질 때는 방식 2가 유리하다.
# 제약 안에서 충분히 통과한다.
def solution_by_sort(phone_numbers: list[str]) -> bool:
    # 방식 2: 문자열 사전순으로 정렬한 뒤 인접한 두 번호만 비교

    # 번호를 문자열 사전순으로 정렬한 새 리스트 생성 (원본 변경 여부 확인)
    sorted_numbers = sorted(phone_numbers)

    # 반복문: 인접한 두 번호를 쌍으로 순회 (인덱스 범위 주의)
    for index in range(len(sorted_numbers)-1):
        # 조건문: 뒤쪽 번호가 앞쪽 번호로 시작하면 (startswith)
        if sorted_numbers[index+1].startswith(sorted_numbers[index]):
            # 접두사 관계가 존재하므로 False 반환
            return False

    # 반복문 종료 후: 접두사 관계가 없으므로 True 반환
    return True

input_list = ["119", "97674223", "1195524421"]
output_result = False
print(solution_by_hash(input_list))
print(solution_by_sort(input_list))
print(output_result)
print("-----------------------")

input_list = ["123", "456", "789"]
output_result = True
print(solution_by_hash(input_list))
print(solution_by_sort(input_list))
print(output_result)
print("-----------------------")

input_list = ["12", "123", "1235", "567", "88"]
output_result = False
print(solution_by_hash(input_list))
print(solution_by_sort(input_list))
print(output_result)
print("-----------------------")

input_list = ["123", "12"]
output_result = False
print(solution_by_hash(input_list))
print(solution_by_sort(input_list))
print(output_result)
print("-----------------------")

input_list = ["12", "34"]
output_result = True
print(solution_by_hash(input_list))
print(solution_by_sort(input_list))
print(output_result)
print("-----------------------")

input_list = ["1"]
output_result = True
print(solution_by_hash(input_list))
print(solution_by_sort(input_list))
print(output_result)
print("-----------------------")
