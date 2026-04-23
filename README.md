# **볼링 게임 계산기**


## **전체구조**


랜덤 게임 생성 -> 점수 데이터 저장 -> 점수 계산 -> 점수판 출력


## **클래스 구조**


### BowlingGame

└ rolls (투구 데이터 저장)

└ roll( ) (데이터 입력)

└ is_strike( ) (스트라이크 판단)

└ is_spare( ) (스페어 판단)

└ strike_score( ) (스트라이크 점수 계산)

└ spare_score( ) (스페어 점수 계산)

└ frame_score( ) (일반 점수 계산)

└ score( ) (누적 점수 계산)


### RandomBowlingGame


└ game (BowlingGame 객체)

└ play( ) (랜덤 게임 진행)

└ show_result( ) (점수판 출력)


## **데이터 흐름 구조**


```
랜덤 값 생성

		↓
        
roll( ) 호출 -> rolls 리스트 저장

		↓
        
score( ) 실행

		↓
        
index 기반으로 데이터 순회

		↓
        
스트라이크 / 스페어 / 일반 판단

		↓
        
점수 누적 -> scores 리스트 생성

		↓
        
show_result( )에서 점수판 출력
```

## **실행 흐름 순서**

```
game = RandomBowlingGame()
game.play()
game.show_result()
```
1. 객체 생성

	-> BowlingGame 내부에 생성

2. play() 실행

	-> 10프레임 랜덤 진행

	-> roll()로 데이터 저장

3. show_result() 실행 -> score() 호출, 누적 점수 계산

	-> 프레임별 출력


## **처리 과정**


1. 입력(랜덤 생성)
	
- 첫 번째 공 : 0~10
	
- 두 번째 공 : 남은 핀 수 만큼

2. 데이터 저장

	rolls = [투구1, 투구2, 투구3, ...]

3. 점수 계산 로직


#### 스트라이크
```
if rolls[index] == 10
```
점수 = 10 + 다음 2번 투구
index += 1


#### 스페어
```
elif rolls[index] + rolls[index+1] == 10
```
점수 = 10 + 다음 1번 투구
index += 2

#### 일반
```
else
```
점수 = 두번 합
index += 2

#### 누적 점수 저장
```
scores.append(score)
```


4. 출력 처리

프레임별로 문자열 변환 후 출력
- 스트라이크 = X
- 스페어 = /
- 일반 = 숫자


## **전체 흐름**
```
[랜덤 생성]
	↓
[rolls 저장]
	↓
[score() → 누적 점수 계산]
	↓
[show_result() → 점수판 출력]
```
