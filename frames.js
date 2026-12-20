/*
 * 포토부스 프레임 목록
 * ─────────────────────────────────────────────
 * 새 프레임 추가 방법
 *   1) PNG 파일을 frames/ 폴더에 넣는다.
 *      - 사진이 들어갈 칸은 "투명"(권장)이거나 "흰색"이면 자동으로 인식됩니다.
 *   2) 아래 목록에 한 줄을 추가한다.
 *      { id: '겹치지않는-영문-id', name: '화면에 보일 이름', layout: '1x4' 또는 '2x2', src: 'frames/파일명.webp' }
 *      (선택) theme: 'yellow' | 'sfc' | 'winter' 를 붙이면 촬영 준비 화면 배경이 그 디자인으로 그려집니다.
 *             (배경은 코드로 그리고 글자·로고만 frames/art-*.webp 그림을 씁니다. index.html 의 ART_THEMES 참고)
 *      (선택) 대신 bg: 'frames/배경.webp' 를 붙이면 그 그림을 배경으로 씁니다.
 *             둘 다 없으면 프레임 그림으로 배경을 자동으로 만듭니다.
 *   3) (선택) python3 build_standalone.py 를 실행하면 파일 하나짜리 버전도 새로 만들어집니다.
 *
 * layout 값은 목록 필터에만 쓰입니다. 칸 개수와 위치는 이미지에서 자동으로 찾습니다.
 * 눈·건물 등 장식이 사진 칸을 가리면 slots에 원본 픽셀 기준 좌표를 여유분까지 포함해 지정합니다.
 */
window.PHOTOBOOTH_FRAMES = [
  { id: 'chungcheongu-1x4', name: '충청U',            layout: '1x4', src: 'frames/chungcheongu-1x4-v2.webp', theme: 'yellow' },
  { id: 'chungcheongu-2x2', name: '충청U',            layout: '2x2', src: 'frames/chungcheongu-2x2-v2.webp', theme: 'yellow' },
  { id: 'sfc-1x4',          name: 'SFC', layout: '1x4', src: 'frames/sfc-1x4.webp', theme: 'sfc' },
  { id: 'sfc-2x2',          name: 'SFC', layout: '2x2', src: 'frames/sfc-2x2.webp', theme: 'sfc' },
  { id: 'usfc-1x4',         name: '겨울대대',         layout: '1x4', src: 'frames/usfc-1x4.webp', theme: 'winter' },
  { id: 'usfc-2x2',         name: '겨울대대',         layout: '2x2', src: 'frames/usfc-2x2.webp', theme: 'winter' },
  {
    id: 'kts-1x4', name: '신대원', layout: '1x4', src: 'frames/kts-1x4-v2.webp', theme: 'kts',
    slots: [46, 784, 1506, 2242].map(y => ({x:32, y, w:936, h:686})),
  },
  {
    id: 'kts-2x2', name: '신대원', layout: '2x2', src: 'frames/kts-2x2-v2.webp', theme: 'kts',
    slots: [
      {x:32, y:44, w:948, h:1436},   {x:1020, y:44, w:948, h:1436},
      {x:32, y:1532, w:948, h:1400}, {x:1020, y:1532, w:948, h:1400},
    ],
  },
];
