from flask import Flask, render_template, request, jsonify
import xml.etree.ElementTree as ET
import re

app = Flask(__name__)

def load_corp_data():
    """XML 파일에서 회사 데이터를 로드합니다."""
    try:
        tree = ET.parse('corp.xml')
        root = tree.getroot()
        
        companies = []
        for list_elem in root.findall('list'):
            company = {
                'corp_code': list_elem.find('corp_code').text if list_elem.find('corp_code') is not None else '',
                'corp_name': list_elem.find('corp_name').text if list_elem.find('corp_name') is not None else '',
                'corp_eng_name': list_elem.find('corp_eng_name').text if list_elem.find('corp_eng_name') is not None else '',
                'stock_code': list_elem.find('stock_code').text if list_elem.find('stock_code') is not None else '',
                'modify_date': list_elem.find('modify_date').text if list_elem.find('modify_date') is not None else ''
            }
            companies.append(company)
        
        return companies
    except Exception as e:
        print(f"XML 파일 로드 중 오류 발생: {e}")
        return []

# 전역 변수로 회사 데이터 저장
companies_data = load_corp_data()

@app.route('/')
def index():
    """메인 페이지를 렌더링합니다."""
    return render_template('index.html')

@app.route('/api/search')
def search_companies():
    """회사명으로 검색하는 API 엔드포인트입니다."""
    query = request.args.get('q', '').strip()
    
    if not query:
        return jsonify({'companies': [], 'total': 0})
    
    # 검색어를 소문자로 변환하고 공백 제거
    query_lower = query.lower()
    
    # 회사명으로 검색 (부분 일치)
    matched_companies = []
    for company in companies_data:
        corp_name = company['corp_name'].lower()
        corp_eng_name = company['corp_eng_name'].lower()
        
        # 한글 회사명 또는 영문 회사명에서 검색
        if query_lower in corp_name or query_lower in corp_eng_name:
            matched_companies.append(company)
    
    # 검색 결과를 회사명 순으로 정렬
    matched_companies.sort(key=lambda x: x['corp_name'])
    
    return jsonify({
        'companies': matched_companies[:50],  # 최대 50개 결과만 반환
        'total': len(matched_companies)
    })

@app.route('/api/company/<corp_code>')
def get_company_info(corp_code):
    """특정 회사의 상세 정보를 반환하는 API 엔드포인트입니다."""
    for company in companies_data:
        if company['corp_code'] == corp_code:
            return jsonify(company)
    
    return jsonify({'error': '회사를 찾을 수 없습니다.'}), 404

if __name__ == '__main__':
    print(f"총 {len(companies_data)}개의 회사 데이터가 로드되었습니다.")
    app.run(debug=True, host='0.0.0.0', port=5000)

