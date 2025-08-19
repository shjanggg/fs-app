# 📊 오픈다트 재무 데이터 분석 서비스

오픈다트 API를 활용한 기업 재무 데이터 시각화 분석 서비스입니다.

## 🚀 주요 기능

### 1. 기업 검색
- `corp.xml` 파일을 데이터베이스로 활용
- 회사명으로 검색하여 기업 코드(corp_code) 조회
- 한글 및 영문 회사명 검색 지원
- 실시간 검색 (타이핑 시 자동 검색)
- 기업 코드 클립보드 복사 기능

## 🛠️ 기술 스택

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Data**: XML 파싱 (corp.xml)
- **UI/UX**: 반응형 디자인, 모던 UI

## 📦 설치 및 실행

### 1. 의존성 설치
```bash
pip install -r requirements.txt
```

### 2. 애플리케이션 실행
```bash
python app.py
```

### 3. 웹 브라우저에서 접속
```
http://localhost:5000
```

## 🔍 사용법

1. **회사 검색**: 검색창에 회사명을 입력하세요
   - 예: "삼성전자", "Apple", "Microsoft"
   - 2글자 이상 입력 시 자동으로 검색이 시작됩니다

2. **결과 확인**: 검색 결과에서 다음 정보를 확인할 수 있습니다
   - 회사명 (한글/영문)
   - 기업 코드 (corp_code)
   - 종목 코드 (stock_code)
   - 수정일자

3. **기업 코드 복사**: 각 회사 카드의 "복사" 버튼을 클릭하여 기업 코드를 클립보드에 복사할 수 있습니다

## 📁 프로젝트 구조

```
vibe_fs5/
├── app.py              # Flask 메인 애플리케이션
├── corp.xml            # 기업 정보 XML 데이터
├── requirements.txt    # Python 의존성 패키지
├── README.md          # 프로젝트 설명서
└── templates/
    └── index.html     # 메인 웹 페이지
```

## 🔧 API 엔드포인트

### GET /api/search
회사명으로 검색하는 API

**Parameters:**
- `q` (string): 검색할 회사명

**Response:**
```json
{
  "companies": [
    {
      "corp_code": "00126380",
      "corp_name": "삼성전자",
      "corp_eng_name": "Samsung Electronics Co., Ltd.",
      "stock_code": "005930",
      "modify_date": "20170630"
    }
  ],
  "total": 1
}
```

### GET /api/company/<corp_code>
특정 회사의 상세 정보를 조회하는 API

**Response:**
```json
{
  "corp_code": "00126380",
  "corp_name": "삼성전자",
  "corp_eng_name": "Samsung Electronics Co., Ltd.",
  "stock_code": "005930",
  "modify_date": "20170630"
}
```

## 🎨 UI/UX 특징

- **모던한 디자인**: 그라데이션 배경과 카드 기반 레이아웃
- **반응형 웹**: 모바일, 태블릿, 데스크톱 모든 기기 지원
- **실시간 검색**: 타이핑 시 자동으로 검색 결과 업데이트
- **부드러운 애니메이션**: 호버 효과와 전환 애니메이션
- **직관적인 인터페이스**: 사용자 친화적인 검색 및 결과 표시

## 🔮 향후 개발 계획

- [ ] 오픈다트 API 연동을 통한 실시간 재무 데이터 조회
- [ ] 재무 데이터 시각화 (차트, 그래프)
- [ ] 기업 비교 분석 기능
- [ ] 재무 지표 계산 및 분석
- [ ] 데이터 내보내기 기능 (Excel, PDF)
- [ ] 사용자 인증 및 즐겨찾기 기능

## 📝 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.

## 🤝 기여하기

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

"# fs-app" 
