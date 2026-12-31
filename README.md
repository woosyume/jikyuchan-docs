# じきゅうちゃん 公式ホームページ

앱 3.0의 서사 「後悔する買いものを、へらす」를 따라가는 일본어 홈페이지입니다. 앱의 캐릭터 그림과 실제 3.0 화면만 사용합니다. 프레임워크 없이 GitHub Pages에서 실행하며, iOS 앱 소스는 수정하지 않습니다.

## 미리보기와 빌드

```sh
python3 scripts/check-site.py
python3 scripts/build-site.py
python3 -m http.server 4173 --bind 127.0.0.1 --directory _site
```

[로컬 미리보기](http://127.0.0.1:4173/)에서 확인합니다. `_site/`는 공개 파일만 포함하며 Git에서 제외됩니다. 원본을 편집하면 다시 빌드합니다.

## 앱 공지 (3.0부터)

앱은 켤 때와 다시 열 때 `notices.json`을 읽어 홈 맨 위와 「お知らせ」 화면에 보여 줍니다. 앱을 새로 배포하지 않고 올리고 내릴 수 있습니다. 2.0.1 이하에는 보이지 않습니다.

1. `notices-test.json`에 적어 push하고, 디버그 빌드에서 확인합니다. 디버그 빌드는 이 파일만 읽습니다.
2. 같은 내용을 `notices.json`으로 옮기고, `notices-test.json`은 다시 비웁니다.
3. push하면 검사 뒤 공개됩니다. 앱에는 사이트 캐시와 앱의 확인 간격 때문에 최대 15분 정도 늦게 보입니다.
4. 내릴 때는 해당 항목을 지웁니다. 지우지 않아도 `end`가 지나면 사라집니다.

```json
{
  "notices": [
    {
      "id": "2027-01-05-chat",
      "kind": "urgent",
      "title": "いま、おしゃべりができません",
      "body": "なおしているところです。きろくや、キープ中の商品は、いつもどおり使えます。",
      "start": "2027-01-05T10:00:00+09:00",
      "end": "2027-01-06T10:00:00+09:00",
      "homeEnd": "2027-01-06T10:00:00+09:00",
      "minVersion": "3.0",
      "maxVersion": "3.0.1",
      "button": "くわしく見る",
      "link": "https://jikyuchan.com/support/"
    }
  ]
}
```

- `kind`: `urgent`(장애, 점검) 또는 `news`(업데이트, 이벤트). 홈에는 한 번에 하나, `urgent`가 먼저 보입니다.
- `homeEnd`(없어도 됨): 이 시각이 지나면 홈에서만 내려가고, `end`까지 「お知らせ」 목록에 한 줄로 남습니다. 빌드 63부터 적용되고, 62는 무시하고 `end`까지 홈에도 보여 줍니다. 홈은 최대 60일, 목록은 최대 400일입니다.
- `"open": "plus"`: `link` 대신 적으면 버튼이 앱 안의 プラス 화면을 엽니다. 이 공지는 プラス 회원에게는 보이지 않습니다. 빌드 63부터 적용되고, 62에서는 버튼 없이 나옵니다.
- `minVersion`, `maxVersion`, `button`, `link`, `open`은 없어도 됩니다. 버전은 양쪽 모두 포함합니다.
- 사용자가 닫은 공지는 홈에 다시 나오지 않습니다. 내용을 고쳐 다시 알리려면 `id`를 바꿉니다.
- 공개되는 글이므로 외부 서비스 이름은 적지 않습니다.

## 본문 구성 (3.0)

Hero「その買いもの、後悔しない？」 → 약속 → 気になった日(공유) → 待っているあいだ(가격) → 金曜日の夜(今週の買いどき) → 決められない夜(じっくり相談) → 決めた日(세 가지 선택) → そのあとも(발견) → 캐릭터와 きせかえ → プラス → LINE 스탬프 → Privacy 소개 → FAQ → Final CTA → 서포트 → Privacy Policy → Footer.

- **그림의 규칙:** Hero의 바닥은 한 상품의 가격선(12,800 → 11,900 → 9,800円, 앱의 예시 기록과 같음)입니다. 섹션도 같은 모양으로 한 단씩 내려갑니다.
- **색:** 앱 `Theme.swift`와 3.0 스크린샷의 장면별 색을 씁니다(공유 살구, 가격 하늘, 買いどき 민트, 상담 노랑, 발견 분홍, プラス 보라). 바탕은 크림, 강조는 코랄입니다.
- **글씨:** 제목은 굵은 고딕(macOS는 凸版文久見出しゴシック, 다른 기기는 ヒラギノ角ゴ 등), 말풍선만 앱의 POP체입니다.
- **문구:** 앱 저장소의 `marketing/app-store/metadata-ja-3.0.md` 규칙을 따릅니다. 「必ず」「最安値」「いつでも」「AI」는 쓰지 않고, 유료 기능은 プラス 섹션에만 둡니다.
- **きせかえ:** 라디오 버튼과 CSS만으로 움직입니다. 고르지 않은 옷은 내려받지 않습니다.
- **계절:** 「ひつじ年のきぐるみ」는 2027년 한정입니다. 시즌이 끝나면 `index.html`의 선택지와 안내 문구를 바꿉니다.

LINE 스탬프 섹션은 공식 판매 상품 `37139155`의 실제 스탬프 4개를 사용합니다. 정적 미리보기는 lazy loading하며, `動きを見る`를 누를 때만 무손실 WebP 애니메이션을 불러옵니다. 모션 감소 설정에서는 정적 이미지만 표시합니다. 원본 출처는 [검증 보고서](docs/line-stickers/report.md)에 있습니다.

## 그림과 실제 앱 화면

`assets/images/v3-*`와 말풍선 글꼴은 앱 저장소에서 다음 명령으로 다시 만듭니다. 화면은 자르고 줄이기만 하며, 원본·영역·해시는 [목록](docs/release-3/asset-sources.json)에 남습니다. 말풍선 문구를 바꾸면 글꼴에 새 글자가 필요하므로 다시 실행합니다.

```sh
python3 scripts/prepare-release-3-assets.py --app-repo '/path/to/jikyuchan'
```

공유 이미지 `v3-og.png`는 [og.html](docs/release-3/og.html)을 1200×630으로 캡처한 것입니다. `v3-`가 아닌 예전 그림은 출처 기록으로만 남아 있고, LINE 스탬프를 빼면 게시되지 않습니다. 자세한 내용은 [그림 출처](assets/images/SOURCES.md)에 있습니다.

## 접근성·SEO·법적 문구

일본어 lang, 의미 있는 제목과 alt, 이미지 크기, 반응형 이미지, lazy loading, skip link, 키보드 포커스, 네이티브 dialog/details를 사용합니다. 모션 감소 설정에서는 부드러운 스크롤을 해제합니다. JavaScript 없이도 본문·메뉴·きせかえ·FAQ를 쓸 수 있습니다.

canonical, WebSite JSON-LD, robots.txt와 sitemap.xml은 그대로이고, title·description·OG/X·favicon은 3.0에 맞춰 바꿨습니다. Privacy Policy 본문은 변경하지 않았습니다. 공식 정책 주소는 [Privacy Policy](https://jikyuchan.com/#privacy)입니다.

## GitHub Pages

`app-ads.txt` authorizes the Google AdMob publisher `pub-5717096365168169` and is included in the public build at `https://jikyuchan.com/app-ads.txt`. After publishing, confirm that this URL returns the plain-text record and request verification in AdMob. The App Store listing's Marketing URL must point to this developer website; app verification and the AdMob readiness review are separate steps.

`.github/workflows/pages.yml`, `CNAME`, `.nojekyll`과 기존 빌드 구성을 유지합니다. 배포 산출물은 `scripts/build-site.py`가 공개 파일만 복사하여 만듭니다. 문서, 출처와 검증 캡처는 게시되지 않습니다.

## サポート (2026-10-17)

`support/index.html` adds the Japanese support page at `/support/`, with visible `support@jikyuchan.com` contact details, email links, issue-report guidance and help topics. The homepage header, footer, FAQ afterword and privacy contact section link to it. Inquiry email data handling is now described in the privacy policy (updated 2026-10-17); this supersedes the earlier note that legal/footer wording was unchanged. The shared navigation works on both pages, with optional homepage-only enhancements guarded. The build includes both pages and their referenced assets, and the sitemap covers both canonical URLs. Integrity checks validate local links and fragments on both pages.

Since 3.0 the page shows the app's own characters. After publishing, set the App Store Connect Support URL to `https://jikyuchan.com/support/`. Email delivery itself must be verified against the configured support mailbox; this site only opens the user's email app and displays the address. No production deployment or App Store Connect change is performed by the local build.
