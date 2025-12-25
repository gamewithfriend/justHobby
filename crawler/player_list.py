"""
네이버 스포츠는 선수/경기 리스트를 JS로 렌더링하므로
requests + BeautifulSoup으로 리스트 수집이 불가능함.

따라서 이 모듈은 '경기 record URL 목록 제공' 역할만 담당한다.
"""

# ✅ 수집할 경기 record 페이지 URL 목록
GAME_URLS = [
    "https://sports.naver.com/game/20251225022F117/record",
    # 필요하면 계속 추가
    # "https://sports.naver.com/game/20251225023F117/record",
]

def fetch_player_list():
    """
    크롤링 대상 경기 URL 목록 반환
    """
    return [{"url": url} for url in GAME_URLS]
