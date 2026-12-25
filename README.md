# 17_algorithms

매주 월요일 오전 6시(KST)에 알고리즘 문제 4개를 공개하는 저장소입니다.

- 문제 원본은 `whale5500d/fundamentals`의 `06_Programing_Language/03_Algorithms/03_알고리즘/` 아래에 정리합니다. 비어 있지 않은 `01_docstring.py`가 있는 문제 폴더만 대기열에 들어갑니다. 그 외 fundamentals 커밋(문서·노트 등)은 대기열에 들어가지 않습니다.
- `queue/`에는 `manifest.txt`만 있습니다. 아직 공개되지 않은 문제 경로 목록이며, 구조 순서대로 정렬됩니다. 새 문제는 하루 두 번(09:17, 21:17 KST) fundamentals를 확인해 자동으로 등록되며, 그 사이에 추가된 문제가 몇 개든 한 번에 모두 등록됩니다(`.github/workflows/sync-queue.yml`).
- `problems/` — 공개된 문제 모음. 공개 시점에 fundamentals에서 같은 상대 경로로 가져옵니다.
- 자동화: `.github/workflows/daily-algorithm.yml` (GitHub Actions, 매주 월요일 06:00 KST, 4문제 공개)
- 백준·프로그래머스·LeetCode 풀이는 BaekjoonHub가 이 저장소로 자동 커밋합니다.
- 알고리즘 문제가 공개될 때 문제마다 Discord 채널로 알림이 전송됩니다. 문서·구조 변경 커밋은 알림이 가지 않습니다.
