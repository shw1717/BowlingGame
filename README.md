#  볼링 게임 계산기

---

##  전체 구조

```
랜덤 게임 생성 → 점수 데이터 저장 → 점수 계산 → 점수판 출력
```

---

##  클래스 구조

###  BowlingGame

볼링 점수 계산을 담당하는 핵심 클래스

```
BowlingGame
 └ rolls                # 투구 데이터 저장 리스트
 └ roll()               # 데이터 입력
 └ is_strike()          # 스트라이크 판단
 └ is_spare()           # 스페어 판단
 └ strike_score()       # 스트라이크 점수 계산
 └ spare_score()        # 스페어 점수 계산
 └ frame_score()        # 일반 점수 계산
 └ score()              # 누적 점수 계산
```

---

###  RandomBowlingGame

게임 진행 및 결과 출력 담당

```
RandomBowlingGame
 └ game                 # BowlingGame 객체
 └ play()               # 랜덤 게임 진행
 └ show_result()        # 점수판 출력
```

---

##  데이터 흐름

```
랜덤 값 생성
    ↓
roll() 호출 → rolls 리스트 저장
    ↓
score() 실행
    ↓
index 기반 데이터 순회
    ↓
스트라이크 / 스페어 / 일반 판단
    ↓
점수 누적 → scores 리스트 생성
    ↓
show_result() → 점수판 출력
```

---

##  실행 흐름

```python
game = RandomBowlingGame()
game.play()
game.show_result()
```

###  단계별 설명

1️ 객체 생성
→ 내부적으로 `BowlingGame` 생성

2️ `play()` 실행
→ 10프레임 랜덤 진행
→ `roll()`로 데이터 저장

3️ `show_result()` 실행
→ `score()` 호출
→ 누적 점수 계산 후 출력

---

##  처리 과정

### 1️ 입력 (랜덤 생성)

* 첫 번째 공: `0 ~ 10`
* 두 번째 공: 남은 핀 수

---

### 2️ 데이터 저장

```python
rolls = [투구1, 투구2, 투구3, ...]
```

---

### 3️ 점수 계산 로직

####  스트라이크

```python
if rolls[index] == 10
```

* 점수 = 10 + 다음 2번 투구
* `index += 1`

---

####  스페어

```python
elif rolls[index] + rolls[index+1] == 10
```

* 점수 = 10 + 다음 1번 투구
* `index += 2`

---

####  일반 점수

```python
else
```

* 점수 = 두 번 투구 합
* `index += 2`

---

### 4️ 누적 점수 저장

```python
scores.append(score)
```

---

### 5️ 출력 처리

프레임별 결과를 문자열로 변환하여 출력

* 스트라이크 → `X`
* 스페어 → `/`
* 일반 → 숫자

---

##  전체 흐름

```
[랜덤 생성]
    ↓
[rolls 저장]
    ↓
[score() → 누적 점수 계산]
    ↓
[show_result() → 점수판 출력]
```

---

##  핵심 특징

* 볼링 점수 계산 규칙 직접 구현
* 객체지향 구조 설계
* 데이터 흐름이 명확한 구조
* 랜덤 기반 게임 시뮬레이션

---

# 볼링 게임 Flet

---

##  사용 기술

###  Language

* Python 3

###  Library / Framework

* **Flet**

  * Python 기반 GUI 프레임워크
  * Flutter 스타일 UI 구성 가능
* **random**

  * 볼링 게임의 랜덤 점수 생성

---

##  주요 기능

###  1. 볼링 점수 계산 로직

* 스트라이크 (X)
* 스페어 (/)
* 일반 점수 처리
* 10프레임 기준 누적 점수 계산

```python
def score(self):
    scores = []
    score = 0
    index = 0

    for frame in range(10):
        if self.is_strike(index):
            score += self.strike_score(index)
            index += 1
        elif self.is_spare(index):
            score += self.spare_score(index)
            index += 2
        else:
            score += self.frame_score(index)
            index += 2

        scores.append(score)

    return scores
```

---

###  2. 랜덤 게임 시뮬레이션

* 실제 볼링 규칙 기반 랜덤 점수 생성
* 10프레임 구조 반영
* 마지막 프레임 보너스 처리 포함

---

###  3. GUI 점수판 출력

* Flet을 활용한 UI 구성
* 프레임별 점수 표시
* 위: 핀 결과 (X, /, 숫자)
* 아래: 누적 점수

---

##  UI 구조

```
[ X ] [ 7 / ] [ 3 6 ] ...
 30     47      56
```

* 각 프레임은 박스 형태로 표현
* 상단: 투구 결과
* 하단: 누적 점수

---

##  코드 구조

```
BowlingGame 클래스
 └ roll()              # 핀 기록
 └ is_strike()         # 스트라이크 판별
 └ is_spare()          # 스페어 판별
 └ strike_score()      # 스트라이크 점수 계산
 └ spare_score()       # 스페어 점수 계산
 └ frame_score()       # 일반 점수 계산
 └ score()             # 전체 점수 계산

main()
 └ UI 생성 (Flet)
 └ 버튼 이벤트 처리
 └ 점수판 렌더링
```

---
