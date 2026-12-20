# 그루마루 국어학원 링크트리

주소: https://grumaru.github.io/

학원 공식 링크 모음 페이지입니다. `main`에 올리면 GitHub Pages로 자동 배포됩니다.

## 링크 바꾸기
`site/index.html` 아래쪽의 `const LINKS = [ ... ]` 목록만 고치면 됩니다.
항목 하나 = `{ id, title, subtitle, url, iconType, featured, badge }`
- `iconType`: homepage / blog / kakao / review (그 밖은 기본 링크 아이콘)
- `url`을 비워 두면 누를 때 "곧 연결될 예정" 안내가 뜹니다 (`emptyMessage`로 문구 지정)
- `featured: true`면 맨 위 강조 카드

## 폴더
| 경로 | 내용 |
|---|---|
| site/index.html | 링크트리 화면 |
| site/manifest.webmanifest | 홈 화면 앱(PWA) 설정 |
| site/icons/ | 학원 로고 아이콘 (tools/make_icons.py로 생성) |
| site/og.jpg | 카카오톡·문자로 링크를 보낼 때 뜨는 미리보기 그림 |
| .github/workflows/pages.yml | site/ 폴더를 GitHub Pages로 배포 |

## 배포 설정 (처음 한 번)
Settings → Pages → Build and deployment → Source: **GitHub Actions**

## 아이콘 다시 만들기
`pip install cairosvg pillow` 후 `python tools/make_icons.py site/icons site/og.jpg`
