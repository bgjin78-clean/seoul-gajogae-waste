# -*- coding: utf-8 -*-
from pathlib import Path
import datetime
import json
import re

ROOT = Path(__file__).resolve().parent
DOMAIN = "https://www.seoul.gajogae-waste.com"
PHONE = "010-4720-3895"
BRAND = "가족애폐기물처리"
TODAY = datetime.date.today().isoformat()

OLD_CASES = [
    ("001", "강남구 가정폐기물 처리 사례", "서울 강남구", "가정폐기물처리", "이사 후 남은 침대, 장롱, 책상, 생활잡화를 정리한 사례입니다."),
    ("002", "마포구 원룸 이사폐기물 정리 사례", "서울 마포구", "이사폐기물처리", "원룸 이사 후 남은 매트리스, 소형가구, 생활폐기물을 정리한 사례입니다."),
    ("003", "영등포구 폐업폐기물 처리 사례", "서울 영등포구", "폐업폐기물처리", "상가 폐업 후 남은 의자, 책상, 진열대, 잡자재를 정리한 사례입니다."),
    ("004", "송파구 대형가구 폐기물 처리 사례", "서울 송파구", "가정폐기물처리", "침대, 소파, 장롱 등 대형가구 중심으로 정리한 사례입니다."),
    ("005", "은평구 빈집정리 폐기물 처리 사례", "서울 은평구", "빈집정리", "오래 비어 있던 주거공간의 생활폐기물과 잔짐을 정리한 사례입니다."),
    ("006", "관악구 생활폐기물 정리 사례", "서울 관악구", "생활폐기물처리", "생활용품, 소형가구, 잡동사니를 분리 정리한 사례입니다."),
    ("007", "서초구 아파트 가정폐기물 처리 사례", "서울 서초구", "가정폐기물처리", "아파트에 쌓여 있던 생활가구와 잔짐을 정리한 사례입니다."),
    ("008", "강서구 이사폐기물 처리 사례", "서울 강서구", "이사폐기물처리", "이사 전후 남은 가구와 생활폐기물을 반출한 사례입니다."),
    ("009", "노원구 빈집정리 폐기물 처리 사례", "서울 노원구", "빈집정리", "비어 있던 주택의 가구와 생활폐기물을 정리한 사례입니다."),
    ("010", "동작구 원룸 생활폐기물 정리 사례", "서울 동작구", "생활폐기물처리", "원룸에 쌓인 생활용품과 소형가구를 분리 정리한 사례입니다."),
    ("011", "광진구 가정폐기물 처리 사례", "서울 광진구", "가정폐기물처리", "단독주택 내부 생활폐기물과 대형가구를 정리한 사례입니다."),
    ("012", "구로구 상가 폐업폐기물 처리 사례", "서울 구로구", "폐업폐기물처리", "폐업 후 남은 집기류와 사무용품을 분류·반출한 사례입니다."),
    ("013", "성북구 이사폐기물 처리 사례", "서울 성북구", "이사폐기물처리", "이사 후 남은 박스류와 가구를 정리한 사례입니다."),
    ("014", "강동구 아파트 잔짐 정리 사례", "서울 강동구", "가정폐기물처리", "아파트 내 잔짐과 생활폐기물을 함께 반출한 사례입니다."),
    ("015", "중랑구 빈집정리 폐기물 처리 사례", "서울 중랑구", "빈집정리", "오래 방치된 공간의 폐기물과 잔여 물품을 정리한 사례입니다."),
    ("016", "용산구 오피스텔 생활폐기물 정리 사례", "서울 용산구", "생활폐기물처리", "오피스텔에 남은 생활용품과 소형가구를 정리한 사례입니다."),
]

NEW_CASES = [
    {
        "num": "017",
        "slug": "jongno",
        "region": "서울 종로구",
        "gu": "종로구",
        "dong": "창신동",
        "place": "다세대주택 3층",
        "service": "이사폐기물처리",
        "service_short": "이사폐기물",
        "title": "종로구 창신동 다세대 이사폐기물 처리 후기",
        "summary": "종로구 창신동 다세대주택 이사 후 남은 침대, 장롱, 박스, 생활폐기물을 계단 반출로 정리한 사례입니다.",
        "date": "2026-06-28",
        "cost": 38,
        "cost_text": "38만원",
        "cost_reason": "기본 25만원에 3층 계단 반출, 골목 이동 거리, 장롱 분해 시간이 더해졌습니다.",
        "vehicle": "1톤 차량 1대",
        "hours": "약 3시간 30분",
        "crew": "작업 인원 3명",
        "items": "침대, 장롱, 이삿짐 박스, 생활잡화, 소형가전",
        "elevator": "엘리베이터 없음",
        "parking": "골목 정차, 차량에서 입구까지 도보 이동",
        "direct": "종로구 창신동 다세대 이사폐기물 처리 비용은 이번 현장에서 38만원이었습니다. 서울 이사폐기물 기본 비용은 25만원부터이며, 계단 반출과 골목 진입 여부에 따라 달라집니다.",
        "story": "종로구 창신동은 다세대주택과 좁은 골목이 많은 지역입니다. 이번 현장은 엘리베이터 없는 3층이었고, 이사 당일 남긴 대형가구와 박스를 오전에 반출해야 했습니다. 가족애폐기물처리는 사진 상담으로 폐기물 양을 확인한 뒤 1톤 차량 1대와 계단 작업 인원 3명을 배치했습니다. 장롱은 현장에서 분해한 뒤 내려왔고, 생활잡화와 박스는 먼저 묶어 동선을 짧게 만들었습니다.",
        "work": "작업 순서는 대형가구 분해, 박스 묶음, 계단 반출, 차량 적재, 마감 확인이었습니다. 종로구 골목은 장시간 주차가 어려워 정차 위치를 먼저 잡고 짧은 순환으로 옮겼습니다. 이사폐기물은 남기는 품목이 한꺼번에 나오는 경우가 많아, 가구와 생활폐기물을 나눠 담으면 적재 효율이 올라갑니다.",
        "cost_detail": "서울 이사폐기물 처리 비용은 25만원부터입니다. 이번 종로구 현장은 폐기물 양이 1톤 1대 수준이었지만 엘리베이터가 없고 3층 계단 작업이라 인원이 한 명 더 필요했습니다. 장롱 분해, 골목 이동, 작업 시간 3시간 30분을 반영해 38만원으로 안내했습니다. 같은 양이라도 엘리베이터와 건물 앞 정차가 가능하면 비용이 낮아질 수 있습니다.",
        "review": "이사 날짜가 정해져 있어서 당일 오전에 끝내야 했는데, 비용이 왜 38만원인지 계단이랑 골목 조건까지 먼저 설명해 주셔서 결정이 쉬웠습니다.",
        "reviewer": "종로구 창신동 고객님",
        "faqs": [
            ("종로구 이사폐기물 처리 비용은 얼마인가요?", "기본 비용은 25만원부터입니다. 이번 창신동 다세대 현장은 계단 반출과 골목 이동이 있어 38만원이었습니다. 정확한 금액은 사진과 층수를 알려주시면 안내합니다."),
            ("종로구에서 당일 이사폐기물 처리가 가능한가요?", "일정과 차량 상황에 따라 당일 또는 익일 작업이 가능합니다. 창신동처럼 골목이 좁은 곳은 정차 위치와 반출 시간을 먼저 확인합니다."),
            ("엘리베이터 없는 다세대도 이사폐기물을 처리할 수 있나요?", "가능합니다. 종로구 다세대주택은 계단 작업이 많아 인원과 분해 여부를 함께 봅니다. 장롱, 침대처럼 부피가 큰 품목은 분해 후 반출합니다."),
            ("종로구 이사폐기물 상담 때 무엇을 보내면 되나요?", "방 사진 3~5장, 주소 또는 동 이름, 층수, 엘리베이터 여부, 남길 가구 목록을 보내주시면 대략적인 비용 범위를 더 정확히 안내할 수 있습니다."),
        ],
    },
    {
        "num": "018",
        "slug": "jung",
        "region": "서울 중구",
        "gu": "중구",
        "dong": "신당동",
        "place": "오피스텔 1룸",
        "service": "쓰레기집청소",
        "service_short": "쓰레기집청소",
        "title": "중구 신당동 오피스텔 쓰레기집청소 후기",
        "summary": "중구 신당동 오피스텔에 쌓인 생활쓰레기와 잔짐을 분리·반출하고 바닥까지 정리한 쓰레기집청소 사례입니다.",
        "date": "2026-07-02",
        "cost": 45,
        "cost_text": "45만원",
        "cost_reason": "폐기물 양이 1톤 2대 분량이었고, 쓰레기 분리와 바닥 청소 시간이 함께 포함됐습니다.",
        "vehicle": "1톤 차량 2대",
        "hours": "약 5시간",
        "crew": "작업 인원 3명",
        "items": "생활쓰레기, 음식물 용기, 옷가지, 소형가구, 잡동사니",
        "elevator": "엘리베이터 사용 가능",
        "parking": "오피스텔 하역 공간 단기 정차",
        "direct": "중구 신당동 오피스텔 쓰레기집청소 비용은 이번 현장에서 45만원이었습니다. 쓰레기집청소는 폐기물 반출과 내부 정리를 함께 하므로, 일반 이사폐기물보다 작업 시간과 차량 대수가 늘어날 수 있습니다.",
        "story": "중구 신당동 오피스텔은 공간이 작아도 적치량이 많으면 1톤 1대로 끝나지 않습니다. 이번 현장은 바닥이 보이지 않을 정도로 생활쓰레기와 옷가지가 쌓여 있었고, 악취 때문에 분리부터 진행했습니다. 가족애폐기물처리는 사진으로 양을 가늠한 뒤 1톤 차량 2대와 작업 인원 3명을 배정했습니다. 먼저 쓰레기 봉투와 재활용을 나누고, 소형가구를 내린 뒤 바닥을 쓸고 마감했습니다.",
        "work": "쓰레기집청소는 버리는 작업과 치우는 작업이 같이 갑니다. 중구 오피스텔은 엘리베이터 사용 시간이 있어 적재 순서를 맞춰 내렸습니다. 음식물 용기와 젖은 쓰레기는 새지 않게 이중으로 담았고, 옷과 비닐류는 부피를 줄여 차량 2대에 나눠 실었습니다. 반출 후 바닥과 주방 앞까지 쓸어 다음 입주나 원상복구 확인이 가능하도록 했습니다.",
        "cost_detail": "서울 쓰레기집청소 비용도 기본 25만원부터 안내하지만, 적치량과 청소 범위에 따라 달라집니다. 이번 중구 현장은 폐기물 처리와 내부 정리를 함께 진행해 45만원이었습니다. 1톤 2대, 작업 5시간, 인원 3명이 기준입니다. 원룸이라도 바닥이 보이지 않으면 차량이 늘어나고, 청소까지 포함되면 이사폐기물 단건보다 비용이 높아질 수 있습니다.",
        "review": "혼자서는 손도 못 대겠던 오피스텔이었습니다. 45만원이 나온 이유를 차량 2대와 청소 범위로 설명해 주셔서 납득이 됐고, 끝나고 나니 바닥이 보였습니다.",
        "reviewer": "중구 신당동 고객님",
        "faqs": [
            ("중구 쓰레기집청소 비용은 얼마인가요?", "기본 비용은 25만원부터입니다. 이번 신당동 오피스텔은 적치량이 많아 폐기물 반출과 내부 정리를 포함해 45만원이었습니다."),
            ("쓰레기집청소와 이사폐기물 처리 비용 차이가 있나요?", "있습니다. 이사폐기물은 남긴 가구·박스 반출이 중심이고, 쓰레기집청소는 분리, 악취 품목 처리, 바닥 정리까지 포함되는 경우가 많습니다."),
            ("중구 오피스텔도 쓰레기집청소가 가능한가요?", "가능합니다. 엘리베이터 사용 시간과 하역 위치를 먼저 확인하고, 사진으로 적치량을 보면 차량 대수를 안내할 수 있습니다."),
            ("쓰레기집청소 상담 시 사진만 보내도 되나요?", "가능합니다. 방 전체, 주방, 화장실, 쌓인 높이 사진과 주소를 보내주시면 중구 현장 기준 대략 비용을 안내합니다."),
        ],
    },
    {
        "num": "019",
        "slug": "seongdong",
        "region": "서울 성동구",
        "gu": "성동구",
        "dong": "성수동",
        "place": "오피스텔",
        "service": "이사폐기물처리",
        "service_short": "이사폐기물",
        "title": "성동구 성수동 오피스텔 이사폐기물 처리 후기",
        "summary": "성동구 성수동 오피스텔 이사 후 남은 매트리스, 책상, 옷장, 생활폐기물을 엘리베이터로 반출한 사례입니다.",
        "date": "2026-07-08",
        "cost": 28,
        "cost_text": "28만원",
        "cost_reason": "1톤 1대 분량이고 엘리베이터 사용이 가능해 기본 비용에 가깝게 안내했습니다.",
        "vehicle": "1톤 차량 1대",
        "hours": "약 2시간 30분",
        "crew": "작업 인원 2명",
        "items": "매트리스, 책상, 옷장, 이삿짐 박스, 생활폐기물",
        "elevator": "엘리베이터 사용 가능",
        "parking": "단지 하역장 단기 이용",
        "direct": "성동구 성수동 오피스텔 이사폐기물 처리 비용은 이번 현장에서 28만원이었습니다. 서울 이사폐기물 기본 비용은 25만원부터이며, 1톤 1대와 엘리베이터 사용이 가능하면 이 구간에 가깝습니다.",
        "story": "성동구 성수동은 오피스텔과 신축 주거가 많아 이사 전후 잔짐 문의가 잦습니다. 이번 현장은 매트리스와 책상, 옷장, 박스 정도로 양이 명확했습니다. 관리사무소 하역 시간을 확인한 뒤 엘리베이터로 내려 1톤 차량 1대에 실었습니다. 가족애폐기물처리는 사진 상담만으로 28만원 범위를 먼저 안내했고, 현장에서도 추가 품목 없이 마쳤습니다.",
        "work": "오피스텔 이사폐기물은 큰 가구보다 매트리스와 소형가구, 박스가 중심인 경우가 많습니다. 성수동 현장은 하역장 대기 시간이 짧아 먼저 큰 물건을 내리고 박스를 이어서 옮겼습니다. 재활용 가능 박스는 묶고, 폐기할 옷장과 매트리스는 차량 안쪽에 고정했습니다. 작업은 2시간 30분 만에 끝났습니다.",
        "cost_detail": "성동구 이사폐기물 비용은 폐기물 양, 차량 대수, 엘리베이터, 하역 가능 여부로 결정됩니다. 이번 성수동 오피스텔은 1톤 1대, 인원 2명, 엘리베이터 사용으로 28만원이었습니다. 기본 25만원에서 매트리스와 옷장 반출 시간이 조금 더해진 금액입니다. 같은 오피스텔이라도 세대 안 잔짐이 많거나 하역이 막히면 비용이 올라갈 수 있습니다.",
        "review": "성수동 오피스텔이라 하역 시간이 짧았는데, 미리 비용을 28만원으로 잡아 주셔서 이사 일정에 맞출 수 있었습니다.",
        "reviewer": "성동구 성수동 고객님",
        "faqs": [
            ("성동구 이사폐기물 처리 비용은 얼마인가요?", "기본 비용은 25만원부터입니다. 이번 성수동 오피스텔은 1톤 1대와 엘리베이터 사용이 가능해 28만원이었습니다."),
            ("성수동 오피스텔 이사 당일에도 폐기물 처리가 되나요?", "하역 시간과 차량 일정이 맞으면 가능합니다. 관리사무소 반출 가능 시간을 알려주시면 맞춰 진행합니다."),
            ("매트리스와 옷장도 이사폐기물에 포함되나요?", "포함됩니다. 성동구 오피스텔 현장은 매트리스, 책상, 옷장, 박스류를 함께 반출하는 경우가 많습니다."),
            ("성동구 이사폐기물은 사진 상담만으로 비용을 알 수 있나요?", "대략 범위는 가능합니다. 방 사진과 층수, 엘리베이터 여부, 하역장 유무를 알려주시면 더 정확합니다."),
        ],
    },
    {
        "num": "020",
        "slug": "seodaemun",
        "region": "서울 서대문구",
        "gu": "서대문구",
        "dong": "연희동",
        "place": "원룸",
        "service": "쓰레기집청소",
        "service_short": "쓰레기집청소",
        "title": "서대문구 연희동 원룸 쓰레기집청소 후기",
        "summary": "서대문구 연희동 원룸에 장기간 쌓인 쓰레기와 생활용품을 분리하고 반출한 뒤 바닥을 정리한 사례입니다.",
        "date": "2026-07-12",
        "cost": 38,
        "cost_text": "38만원",
        "cost_reason": "원룸이지만 적치 높이가 높아 분리 시간이 길었고, 1톤 1대에 청소 마감이 포함됐습니다.",
        "vehicle": "1톤 차량 1대",
        "hours": "약 4시간",
        "crew": "작업 인원 2명",
        "items": "생활쓰레기, 배달용기, 옷, 이불, 소형가구",
        "elevator": "엘리베이터 없음",
        "parking": "골목 단기 정차",
        "direct": "서대문구 연희동 원룸 쓰레기집청소 비용은 이번 현장에서 38만원이었습니다. 원룸 쓰레기집청소라도 적치량이 많으면 25만원 기본보다 작업 시간과 인원이 늘어납니다.",
        "story": "서대문구 연희동·신촌 일대는 원룸이 많아 혼자 지내다 쌓인 쓰레기집 문의가 있습니다. 이번 현장은 배달용기와 옷, 이불이 층을 이루고 있어 먼저 걸어 다닐 길을 만들었습니다. 가족애폐기물처리는 사진으로 높이를 확인한 뒤 1톤 차량 1대와 인원 2명을 보냈습니다. 엘리베이터가 없어 계단으로 내려야 했고, 젖은 쓰레기는 새지 않게 따로 담았습니다.",
        "work": "원룸 쓰레기집청소는 공간이 좁아 한 번에 많이 옮기기보다 분리 후 반복 반출이 안전합니다. 연희동 현장은 골목 정차 시간이 짧아 차량을 가까이 두고 순환했습니다. 버릴 것과 남길 소량은 고객이 미리 표시해 두어 작업이 수월했습니다. 반출 후 바닥과 싱크대 앞을 쓸어 다음 청소나 퇴실 점검이 가능하게 했습니다.",
        "cost_detail": "서대문구 쓰레기집청소 기본 안내도 25만원부터입니다. 이번 연희동 원룸은 양 자체는 1톤 1대였지만 분리와 계단 반출, 바닥 정리까지 4시간이 걸려 38만원이었습니다. 같은 원룸이라도 바닥이 보이면 비용이 낮아지고, 베란다·화장실까지 적치되면 차량이나 인원이 늘어날 수 있습니다.",
        "review": "원룸이라 싸게만 생각했었는데, 쌓인 높이와 계단 때문에 38만원이 나온다고 미리 말해 주셔서 현장 가서 당황하지 않았습니다.",
        "reviewer": "서대문구 연희동 고객님",
        "faqs": [
            ("서대문구 쓰레기집청소 비용은 얼마인가요?", "기본 비용은 25만원부터입니다. 이번 연희동 원룸은 적치량과 계단 반출, 바닥 정리를 포함해 38만원이었습니다."),
            ("원룸 쓰레기집도 당일 청소가 가능한가요?", "사진과 주소를 주시면 당일·익일 가능 여부를 안내합니다. 서대문구 원룸은 골목 정차와 층수를 함께 봅니다."),
            ("쓰레기만 버리고 청소는 안 해도 되나요?", "반출만 원하시면 범위에 맞춰 안내합니다. 쓰레기집청소는 보통 분리·반출 후 바닥이 보이게 정리하는 범위까지 상담합니다."),
            ("서대문구 쓰레기집청소는 어떤 사진을 보내면 좋나요?", "문 앞에서 찍은 전체 컷, 쌓인 높이, 주방·화장실 사진을 보내주시면 차량 대수와 비용 범위를 잡기 쉽습니다."),
        ],
    },
    {
        "num": "021",
        "slug": "yangcheon",
        "region": "서울 양천구",
        "gu": "양천구",
        "dong": "목동",
        "place": "아파트 32평",
        "service": "이사폐기물처리",
        "service_short": "이사폐기물",
        "title": "양천구 목동 아파트 이사폐기물 처리 후기",
        "summary": "양천구 목동 아파트 이사 후 남은 침대, 소파, 장롱, 생활폐기물을 1톤 차량 2대로 반출한 사례입니다.",
        "date": "2026-07-18",
        "cost": 42,
        "cost_text": "42만원",
        "cost_reason": "대형가구가 많아 1톤 2대가 필요했고, 단지 엘리베이터 사용 시간을 맞춰 진행했습니다.",
        "vehicle": "1톤 차량 2대",
        "hours": "약 4시간",
        "crew": "작업 인원 3명",
        "items": "침대, 소파, 장롱, 식탁, 생활잡화, 이삿짐 잔짐",
        "elevator": "엘리베이터 사용, 단지 반출 시간 제한",
        "parking": "아파트 하역 공간 이용",
        "direct": "양천구 목동 아파트 이사폐기물 처리 비용은 이번 현장에서 42만원이었습니다. 서울 이사폐기물 기본 비용은 25만원부터이며, 대형가구와 1톤 2대 작업이면 이보다 높아집니다.",
        "story": "양천구 목동은 대단지 아파트가 많아 이사 전후 대형가구 처리 문의가 많습니다. 이번 32평 현장은 침대, 소파, 장롱, 식탁이 남아 1톤 1대로는 부족했습니다. 가족애폐기물처리는 사진으로 부피를 확인한 뒤 차량 2대와 인원 3명을 배치했습니다. 관리사무소 반출 시간을 맞춰 엘리베이터를 사용했고, 장롱은 분해 후 내렸습니다.",
        "work": "아파트 이사폐기물은 단지 규칙이 작업 시간을 좌우합니다. 목동 현장은 오전 하역이 가능해 큰 가구부터 내렸습니다. 소파와 침대는 부피가 커서 차량 한 대를 먼저 채우고, 나머지 잔짐과 생활폐기물은 두 번째 차량에 실었습니다. 작업은 약 4시간 걸렸고 세대 안 잔여 폐기물은 남기지 않았습니다.",
        "cost_detail": "양천구 이사폐기물 비용은 25만원부터입니다. 이번 목동 아파트는 대형가구 중심이라 1톤 2대, 인원 3명, 4시간 작업으로 42만원이었습니다. 비용에 영향을 준 것은 장롱 분해, 소파 반출, 단지 엘리베이터 대기입니다. 잔짐만 있는 소량이면 1톤 1대로 낮아질 수 있고, 붙박이 철거나 베란다 적치가 있으면 더 늘어날 수 있습니다.",
        "review": "목동 아파트라 하역 시간이 정해져 있었는데, 42만원에 차량 2대로 오전에 끝내 주셔서 이사 일정과 맞았습니다.",
        "reviewer": "양천구 목동 고객님",
        "faqs": [
            ("양천구 이사폐기물 처리 비용은 얼마인가요?", "기본 비용은 25만원부터입니다. 이번 목동 아파트 32평은 대형가구가 많아 1톤 2대 기준으로 42만원이었습니다."),
            ("목동 아파트 이사폐기물은 관리사무소 허락이 필요한가요?", "단지마다 다릅니다. 반출 시간과 엘리베이터 사용 여부를 미리 확인하면 대기 없이 진행할 수 있습니다."),
            ("침대, 소파, 장롱을 한 번에 처리할 수 있나요?", "가능합니다. 부피에 따라 차량이 1대에서 2대로 늘어나며, 이번 양천구 현장도 2대가 필요했습니다."),
            ("양천구 이사폐기물 비용을 미리 알 수 있나요?", "가구가 보이는 사진, 평수, 엘리베이터 여부, 하역 가능 시간을 알려주시면 대략 범위를 안내합니다."),
        ],
    },
    {
        "num": "022",
        "slug": "dobong",
        "region": "서울 도봉구",
        "gu": "도봉구",
        "dong": "쌍문동",
        "place": "다세대주택 전체",
        "service": "쓰레기집청소",
        "service_short": "쓰레기집청소",
        "title": "도봉구 쌍문동 다세대 쓰레기집청소 후기",
        "summary": "도봉구 쌍문동 다세대주택에 방치된 생활쓰레기와 가구를 1톤 2대로 비우고 내부까지 정리한 사례입니다.",
        "date": "2026-07-22",
        "cost": 55,
        "cost_text": "55만원",
        "cost_reason": "방 2곳과 거실까지 적치되어 1톤 2대, 6시간, 인원 3명이 필요했습니다.",
        "vehicle": "1톤 차량 2대",
        "hours": "약 6시간",
        "crew": "작업 인원 3명",
        "items": "생활쓰레기, 가구류, 이불, 잡동사니, 주방폐기물",
        "elevator": "엘리베이터 없음",
        "parking": "골목형 주거지, 차량 순환 반출",
        "direct": "도봉구 쌍문동 다세대 쓰레기집청소 비용은 이번 현장에서 55만원이었습니다. 쓰레기집청소는 적치 범위가 집 전체로 넓어지면 25만원 기본보다 차량과 작업 시간이 크게 늘어납니다.",
        "story": "도봉구 쌍문동은 다세대·골목형 주택이 많아 차량 진입보다 옮기는 거리가 중요한 지역입니다. 이번 현장은 오래 손대지 못한 집으로, 방 2곳과 거실에 쓰레기와 가구가 섞여 있었습니다. 가족애폐기물처리는 사진으로 방별 적치를 확인한 뒤 1톤 2대와 인원 3명을 배정했습니다. 계단 반출이라 큰 가구는 분해하고, 쓰레기는 종류별로 나눠 담았습니다.",
        "work": "집 전체 쓰레기집청소는 한 방을 비워 작업 공간을 만드는 것부터 시작합니다. 쌍문동 현장은 골목 정차가 짧아 차량을 교대로 붙였습니다. 오전에는 쓰레기와 이불, 오후에는 가구와 주방 폐기물 순으로 진행했고, 마지막에 바닥을 쓸어 공간이 드러나게 했습니다. 총 작업 시간은 약 6시간이었습니다.",
        "cost_detail": "도봉구 쓰레기집청소 기본 안내 비용은 25만원부터입니다. 이번 쌍문동 다세대는 범위가 넓어 55만원이었습니다. 1톤 2대, 계단 작업, 6시간, 인원 3명이 반영됐습니다. 방 하나만 비우는 부분 작업이면 낮아질 수 있고, 베란다·창고까지 포함되면 더 늘어날 수 있습니다. 상담 시 방별 사진을 주시면 범위를 나눠 안내할 수 있습니다.",
        "review": "집 전체가 막막했는데 방별로 비용을 설명해 주셨습니다. 55만원이 부담이긴 했지만 차량 2대와 6시간 작업이 들어간다고 하니 이해가 됐습니다.",
        "reviewer": "도봉구 쌍문동 고객님",
        "faqs": [
            ("도봉구 쓰레기집청소 비용은 얼마인가요?", "기본 비용은 25만원부터입니다. 이번 쌍문동 다세대 전체 정리는 1톤 2대와 6시간 작업으로 55만원이었습니다."),
            ("방 일부만 쓰레기집청소를 할 수 있나요?", "가능합니다. 도봉구 현장도 방 단위로 범위를 나누면 차량과 비용을 줄일 수 있습니다."),
            ("골목이 좁아도 쓰레기집청소가 되나요?", "됩니다. 쌍문동처럼 골목형이면 정차 위치와 옮기는 거리를 보고 인원과 시간을 안내합니다."),
            ("도봉구 쓰레기집청소는 하루 만에 끝나나요?", "적치량에 따라 다릅니다. 이번 현장은 6시간 만에 끝났고, 양이 더 많으면 일정 조율이 필요할 수 있습니다."),
        ],
    },
    {
        "num": "023",
        "slug": "dongdaemun",
        "region": "서울 동대문구",
        "gu": "동대문구",
        "dong": "회기동",
        "place": "원룸",
        "service": "이사폐기물처리",
        "service_short": "이사폐기물",
        "title": "동대문구 회기동 원룸 이사폐기물 처리 후기",
        "summary": "동대문구 회기동 원룸 이사 후 남은 매트리스, 책상, 박스, 생활폐기물을 기본 비용 구간에서 반출한 사례입니다.",
        "date": "2026-07-26",
        "cost": 25,
        "cost_text": "25만원",
        "cost_reason": "1톤 1대 소량이고 반출 동선이 짧아 기본 비용 25만원으로 진행했습니다.",
        "vehicle": "1톤 차량 1대",
        "hours": "약 2시간",
        "crew": "작업 인원 2명",
        "items": "매트리스, 책상, 의자, 이삿짐 박스, 생활잡화",
        "elevator": "엘리베이터 없음, 2층",
        "parking": "건물 앞 단기 정차",
        "direct": "동대문구 회기동 원룸 이사폐기물 처리 비용은 이번 현장에서 25만원이었습니다. 서울 이사폐기물 기본 비용 시작점이 25만원이며, 1톤 1대 소량과 짧은 동선이면 이 구간에 해당합니다.",
        "story": "동대문구 회기동은 원룸과 학생·직장인 이사가 많은 편입니다. 이번 현장은 매트리스와 책상, 박스 몇 개가 남아 양이 분명했습니다. 2층이라 계단은 있었지만 거리가 짧아 인원 2명으로 충분했습니다. 가족애폐기물처리는 사진 확인 후 기본 25만원으로 안내했고, 현장에서 추가 품목 없이 2시간 안에 마쳤습니다.",
        "work": "원룸 이사폐기물은 매트리스가 부피를 많이 차지합니다. 회기동 현장은 매트리스를 먼저 내리고 책상과 박스를 이어서 실었습니다. 건물 앞 정차가 가능해 이동 시간이 짧았습니다. 생활잡화는 한 봉지로 모아 적재 공간을 남기지 않았습니다.",
        "cost_detail": "동대문구 이사폐기물 처리 비용은 25만원부터입니다. 이번 회기동 원룸은 소량이라 기본 비용 그대로 25만원이었습니다. 2층 계단이 있었지만 품목이 적어 인원 가산이 없었습니다. 반대로 장롱이 있거나 4층 이상 계단 작업이면 비용이 올라갈 수 있습니다. 상담 시 매트리스 유무와 층수만 알려주셔도 범위가 갈립니다.",
        "review": "원룸이라 큰돈이 들까 봐 걱정했는데 25만원부터라는 안내가 실제 견적과 같아서 바로 진행했습니다.",
        "reviewer": "동대문구 회기동 고객님",
        "faqs": [
            ("동대문구 이사폐기물 처리 비용은 얼마인가요?", "기본 비용은 25만원부터입니다. 이번 회기동 원룸은 1톤 1대 소량이라 25만원으로 진행했습니다."),
            ("회기동 원룸 이삿날 잔짐만 버려도 되나요?", "가능합니다. 매트리스, 책상, 박스처럼 남은 품목만 골라 반출할 수 있습니다."),
            ("동대문구 이사폐기물은 당일 가능한가요?", "차량 일정에 따라 가능합니다. 원룸 소량은 당일 배차가 비교적 쉬운 편입니다."),
            ("기본 25만원에 포함되는 것은 무엇인가요?", "1톤 1대 기준의 일반 반출입니다. 층수, 대형가구, 차량 추가가 있으면 비용이 달라집니다."),
        ],
    },
    {
        "num": "024",
        "slug": "gangbuk",
        "region": "서울 강북구",
        "gu": "강북구",
        "dong": "미아동",
        "place": "빌라 투룸",
        "service": "쓰레기집청소",
        "service_short": "쓰레기집청소",
        "title": "강북구 미아동 빌라 쓰레기집청소 후기",
        "summary": "강북구 미아동 빌라 투룸에 쌓인 쓰레기와 가구를 분리·반출하고 바닥을 정리한 쓰레기집청소 사례입니다.",
        "date": "2026-08-01",
        "cost": 48,
        "cost_text": "48만원",
        "cost_reason": "투룸 적치와 계단 반출로 1톤 2대, 인원 3명, 5시간이 필요했습니다.",
        "vehicle": "1톤 차량 2대",
        "hours": "약 5시간",
        "crew": "작업 인원 3명",
        "items": "생활쓰레기, 옷, 침대, 냉장고 주변 잡화, 주방폐기물",
        "elevator": "엘리베이터 없음, 3층",
        "parking": "이면도로 단기 정차",
        "direct": "강북구 미아동 빌라 쓰레기집청소 비용은 이번 현장에서 48만원이었습니다. 쓰레기집청소는 폐기물 양뿐 아니라 계단 층수와 청소 범위가 비용에 직접 반영됩니다.",
        "story": "강북구 미아동은 빌라와 다세대가 밀집해 엘리베이터 없는 현장이 많습니다. 이번 투룸은 한 방에 옷과 쓰레기가, 다른 방에 침대와 잡화가 쌓여 있었습니다. 가족애폐기물처리는 방별 사진으로 1톤 2대가 필요하다고 안내한 뒤 인원 3명을 보냈습니다. 3층 계단이라 무거운 물건은 분해하고, 쓰레기는 먼저 내려 통로를 확보했습니다.",
        "work": "빌라 쓰레기집청소는 계단을 막지 않는 것이 중요합니다. 미아동 현장은 작은 쓰레기부터 내려 동선을 만들고 침대를 마지막에 반출했습니다. 냉장고 주변 음식물 쓰레기는 별도 포장했고, 반출 후 두 방과 거실 바닥을 쓸었습니다. 작업은 약 5시간 걸렸습니다.",
        "cost_detail": "강북구 쓰레기집청소 기본 비용은 25만원부터입니다. 이번 미아동 빌라 투룸은 48만원이었습니다. 1톤 2대, 3층 계단, 5시간, 내부 정리 포함입니다. 원룸보다 방이 늘면 적치량과 이동 횟수가 늘어 비용이 올라갑니다. 부분 정리만 원하시면 방 단위로 견적을 나눌 수 있습니다.",
        "review": "3층 빌라라 업체가 난색을 보일까 걱정했는데, 48만원에 계단 작업과 차량 2대를 포함한다고 명확히 말해 주셨습니다.",
        "reviewer": "강북구 미아동 고객님",
        "faqs": [
            ("강북구 쓰레기집청소 비용은 얼마인가요?", "기본 비용은 25만원부터입니다. 이번 미아동 빌라 투룸은 계단 반출과 1톤 2대 작업으로 48만원이었습니다."),
            ("엘리베이터 없는 빌라도 쓰레기집청소가 되나요?", "됩니다. 강북구 빌라는 층수와 물건 무게를 보고 인원을 늘립니다. 이번 현장은 3층, 인원 3명이었습니다."),
            ("침대와 쓰레기를 함께 처리할 수 있나요?", "가능합니다. 쓰레기집청소는 생활쓰레기와 가구를 한 일정에 같이 반출하는 경우가 많습니다."),
            ("강북구 쓰레기집청소 상담은 어떻게 하나요?", "방 사진, 층수, 엘리베이터 여부, 주소 또는 동 이름을 전화 010-4720-3895로 알려주시면 비용 범위를 안내합니다."),
        ],
    },
    {
        "num": "025",
        "slug": "geumcheon",
        "region": "서울 금천구",
        "gu": "금천구",
        "dong": "독산동",
        "place": "빌라 3층",
        "service": "이사폐기물처리",
        "service_short": "이사폐기물",
        "title": "금천구 독산동 빌라 이사폐기물 처리 후기",
        "summary": "금천구 독산동 빌라 이사 전 남은 장롱, 침대, 가전 주변 잔짐과 생활폐기물을 계단 반출한 사례입니다.",
        "date": "2026-08-06",
        "cost": 35,
        "cost_text": "35만원",
        "cost_reason": "1톤 1대 양이지만 엘리베이터 없는 3층이라 인원과 분해 시간이 더해졌습니다.",
        "vehicle": "1톤 차량 1대",
        "hours": "약 3시간",
        "crew": "작업 인원 3명",
        "items": "장롱, 침대, 소형가전, 이삿짐 박스, 생활폐기물",
        "elevator": "엘리베이터 없음",
        "parking": "건물 앞 이면도로 정차",
        "direct": "금천구 독산동 빌라 이사폐기물 처리 비용은 이번 현장에서 35만원이었습니다. 서울 이사폐기물 기본 비용은 25만원부터이며, 3층 계단과 장롱 분해가 있으면 인원 비용이 더해집니다.",
        "story": "금천구 독산동은 빌라 밀집 지역으로 이사 전 잔짐 처리 문의가 있습니다. 이번 현장은 장롱과 침대가 남아 부피는 1톤 1대였지만 엘리베이터가 없었습니다. 가족애폐기물처리는 사진으로 장롱 크기를 확인한 뒤 분해 도구와 인원 3명을 준비했습니다. 이사 전날 오후에 맞춰 반출했고, 세대 안은 다음 청소가 가능하도록 비웠습니다.",
        "work": "빌라 이사폐기물은 계단 폭에 맞게 가구를 분해하는 것이 핵심입니다. 독산동 현장은 장롱을 해체해 내려왔고 침대 프레임을 분리했습니다. 박스와 생활폐기물은 먼저 내려 계단을 확보했습니다. 이면도로 정차 시간을 짧게 쓰기 위해 적재를 연속으로 진행했고, 3시간 만에 끝났습니다.",
        "cost_detail": "금천구 이사폐기물 비용은 25만원부터입니다. 이번 독산동 빌라는 양 자체는 1톤 1대였으나 3층 계단과 장롱 분해로 35만원이었습니다. 엘리베이터만 있어도 인원을 줄일 수 있어 비용이 낮아질 수 있습니다. 가산동·독산동 오피스텔처럼 하역이 쉬운 곳은 기본 구간에 더 가깝습니다.",
        "review": "장롱 때문에 비용이 많이 나올까 걱정했는데, 1톤 1대에 계단 작업이라 35만원이라고 미리 알려주셔서 이사 예산을 맞출 수 있었습니다.",
        "reviewer": "금천구 독산동 고객님",
        "faqs": [
            ("금천구 이사폐기물 처리 비용은 얼마인가요?", "기본 비용은 25만원부터입니다. 이번 독산동 빌라 3층은 장롱 분해와 계단 반출로 35만원이었습니다."),
            ("장롱이 있으면 비용이 많이 올라가나요?", "부피와 분해 시간이 추가됩니다. 금천구 이번 현장은 1톤 1대 범위 안에서 인원만 늘어 35만원이었습니다."),
            ("금천구 빌라 이사 전날에도 처리가 가능한가요?", "일정만 맞으면 가능합니다. 독산동 현장도 이사 전날 오후에 진행했습니다."),
            ("금천구 이사폐기물 상담 시 필요한 정보는 무엇인가요?", "가구가 보이는 사진, 층수, 엘리베이터 여부, 희망 날짜를 알려주시면 비용 범위를 안내합니다."),
        ],
    },
    {
        "num": "026",
        "slug": "gwanak",
        "region": "서울 관악구",
        "gu": "관악구",
        "dong": "신림동",
        "place": "원룸",
        "service": "쓰레기집청소",
        "service_short": "쓰레기집청소",
        "title": "관악구 신림동 원룸 쓰레기집청소 후기",
        "summary": "관악구 신림동 원룸에 쌓인 쓰레기와 생활용품을 분리·반출하고 퇴실 가능 상태로 정리한 사례입니다.",
        "date": "2026-08-11",
        "cost": 32,
        "cost_text": "32만원",
        "cost_reason": "원룸 1톤 1대 분량에 분리와 바닥 정리가 포함되어 기본 비용보다 조금 높았습니다.",
        "vehicle": "1톤 차량 1대",
        "hours": "약 3시간 30분",
        "crew": "작업 인원 2명",
        "items": "생활쓰레기, 배달용기, 옷, 매트리스, 소형가구",
        "elevator": "엘리베이터 없음, 2층",
        "parking": "원룸촌 골목 단기 정차",
        "direct": "관악구 신림동 원룸 쓰레기집청소 비용은 이번 현장에서 32만원이었습니다. 서울 쓰레기집청소 기본 비용은 25만원부터이며, 원룸이라도 적치와 청소가 있으면 이보다 조금 높아질 수 있습니다.",
        "story": "관악구 신림동은 원룸이 밀집해 퇴실 전 쓰레기집청소 문의가 많습니다. 이번 현장은 매트리스와 옷, 배달용기가 섞여 있어 분리부터 필요했습니다. 가족애폐기물처리는 사진으로 1톤 1대로 가능하다고 보고 인원 2명을 보냈습니다. 2층 계단이라 큰 부담은 아니었고, 골목 정차를 짧게 쓰기 위해 먼저 쓰레기를 묶어 내렸습니다.",
        "work": "신림동 원룸 쓰레기집청소는 퇴실 일정에 맞추는 경우가 많습니다. 이번 작업은 쓰레기 분리, 매트리스 반출, 소형가구 이동, 바닥 쓸기 순이었습니다. 남는 물건은 고객이 미리 한쪽에 모아 두어 오인 폐기 없이 진행했습니다. 3시간 30분 뒤 원룸은 빈 방으로 확인됐습니다.",
        "cost_detail": "관악구 쓰레기집청소 비용은 25만원부터입니다. 이번 신림동 원룸은 반출과 바닥 정리를 포함해 32만원이었습니다. 1톤 1대, 2층, 인원 2명 기준입니다. 단순 잔짐만 있으면 이사폐기물 25만원 구간에 가깝고, 바닥이 안 보이거나 화장실까지 적치되면 시간과 비용이 늘어납니다.",
        "review": "퇴실 하루 전에 급하게 연락했는데, 32만원에 쓰레기와 매트리스까지 처리해 주셔서 보증금 정산이 가능했습니다.",
        "reviewer": "관악구 신림동 고객님",
        "faqs": [
            ("관악구 쓰레기집청소 비용은 얼마인가요?", "기본 비용은 25만원부터입니다. 이번 신림동 원룸은 분리·반출과 바닥 정리를 포함해 32만원이었습니다."),
            ("신림동 원룸 퇴실 전 쓰레기집청소가 가능한가요?", "가능합니다. 퇴실 날짜와 사진을 알려주시면 당일·익일 가능 여부를 안내합니다."),
            ("쓰레기집청소할 때 매트리스도 가져가나요?", "가져갑니다. 관악구 원룸 현장은 매트리스와 생활쓰레기를 한 번에 처리하는 경우가 많습니다."),
            ("관악구 쓰레기집청소는 얼마 전에 예약해야 하나요?", "사진 상담은 바로 가능하고, 작업은 일정에 따라 당일에도 가능한 경우가 있습니다. 퇴실이 임박하면 먼저 전화 010-4720-3895로 연락해 주세요."),
        ],
    },
]

from namyangju_near_cases import NEAR_CASES
NEW_CASES.extend(NEAR_CASES)


def ld(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def related_same_type(current):
    others = [c for c in NEW_CASES if c["service"] == current["service"] and c["num"] != current["num"]]
    if int(current["num"]) >= 27:
        near = [c for c in others if int(c["num"]) >= 27]
        near.sort(key=lambda x: abs(int(x["num"]) - int(current["num"])))
        if len(near) >= 2:
            return near[:2]
    return others[:2]


def build_case_page(c):
    url = f"{DOMAIN}/cases/case-{c['num']}/"
    img_before = f"{DOMAIN}/images/cases/waste-before-{c['num']}.jpg"
    img_after = f"{DOMAIN}/images/cases/waste-after-{c['num']}.jpg"
    region_url = f"{DOMAIN}/{c['slug']}/"
    keywords = f"{c['gu']} {c['service_short']}, {c['gu']} {c['service_short']} 비용, {c['dong']} {c['service_short']}, 서울 {c['service_short']} 후기, {c['service_short']} {c['cost_text']}"
    desc = (
        f"{c['gu']} {c['dong']} {c['service_short']} 실제 작업후기. "
        f"이번 현장 비용 {c['cost_text']}. {c['summary']} 기본 25만원부터, 상담 {PHONE}."
    )
    title = f"{c['title']} | 비용 {c['cost_text']} · {BRAND}"

    faq_entities = [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in c["faqs"]
    ]
    related = related_same_type(c)
    related_html = "\n".join(
        f'<a href="../case-{r["num"]}/"><strong>{r["gu"]} {r["service_short"]}</strong><span>{r["cost_text"]} · {r["place"]}</span></a>'
        for r in related
    )

    faq_html = "\n".join(
        f'<article class="faq-item"><h3>{q}</h3><p>{a}</p></article>'
        for q, a in c["faqs"]
    )

    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": c["title"],
            "description": desc,
            "datePublished": c["date"],
            "dateModified": TODAY,
            "inLanguage": "ko-KR",
            "mainEntityOfPage": url,
            "image": [img_before, img_after],
            "author": {"@type": "Organization", "name": BRAND, "telephone": PHONE, "url": DOMAIN + "/"},
            "publisher": {
                "@type": "Organization",
                "name": BRAND,
                "telephone": PHONE,
                "url": DOMAIN + "/",
            },
            "about": [c["service_short"], c["gu"], "폐기물처리 비용"],
            "keywords": keywords,
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": faq_entities,
        },
        {
            "@context": "https://schema.org",
            "@type": "Service",
            "name": f"{c['gu']} {c['service_short']}",
            "serviceType": c["service"],
            "provider": {
                "@type": "LocalBusiness",
                "name": BRAND,
                "telephone": PHONE,
                "priceRange": "25만원부터",
                "url": DOMAIN + "/",
                "address": {"@type": "PostalAddress", "addressRegion": "서울특별시", "addressCountry": "KR"},
            },
            "areaServed": {"@type": "AdministrativeArea", "name": f"서울특별시 {c['gu']}"},
            "offers": {
                "@type": "Offer",
                "price": str(c["cost"] * 10000),
                "priceCurrency": "KRW",
                "availability": "https://schema.org/InStock",
                "url": url,
                "description": f"이번 {c['gu']} {c['dong']} 현장 작업 비용 {c['cost_text']}. 서울 {c['service_short']} 기본 25만원부터.",
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "서울 폐기물처리", "item": DOMAIN + "/"},
                {"@type": "ListItem", "position": 2, "name": "작업후기", "item": DOMAIN + "/cases/"},
                {"@type": "ListItem", "position": 3, "name": c["title"], "item": url},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "Review",
            "itemReviewed": {
                "@type": "Service",
                "name": f"{c['gu']} {c['service_short']}",
                "provider": {"@type": "LocalBusiness", "name": BRAND, "telephone": PHONE},
            },
            "reviewRating": {"@type": "Rating", "ratingValue": "5", "bestRating": "5"},
            "author": {"@type": "Person", "name": c["reviewer"]},
            "reviewBody": c["review"],
            "datePublished": c["date"],
        },
    ]

    schema_tags = "\n  ".join(f'<script type="application/ld+json">{ld(s)}</script>' for s in schemas)

    html = f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="keywords" content="{keywords}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{img_after}">
  <meta property="article:published_time" content="{c['date']}">
  <meta property="article:modified_time" content="{TODAY}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" href="../../images/main/favicon.png">
  <link rel="stylesheet" href="../../style.css">
  {schema_tags}
</head>
<body>
  <div class="topbar">
    <div class="container">
      <span>{c['gu']} {c['service_short']} · 비용 {c['cost_text']} · 기본 25만원부터</span>
      <strong>상담전화 {PHONE}</strong>
    </div>
  </div>

  <header class="header">
    <div class="container nav">
      <a class="logo" href="../../index.html">{BRAND}<small>{c['region']} {c['service_short']} 후기</small></a>
      <a class="call-btn" href="tel:{PHONE}">{PHONE}</a>
    </div>
  </header>

  <section class="section">
    <div class="container">
      <nav class="breadcrumb" aria-label="breadcrumb">
        <a href="../../index.html">서울 폐기물처리</a>
        <span>/</span>
        <a href="../">작업후기</a>
        <span>/</span>
        <a href="../../{c['slug']}/">{c['gu']} 폐기물처리</a>
        <span>/</span>
        <strong>{c['service_short']}</strong>
      </nav>

      <div class="section-title">
        <span>{c['service']} 작업후기</span>
        <h1>{c['title']}</h1>
        <p>{c['summary']}</p>
      </div>

      <div class="answer-box">
        <strong>핵심 답변</strong>
        <p>{c['direct']}</p>
      </div>

      <div class="case-detail-images">
        <figure>
          <img src="../../images/cases/waste-before-{c['num']}.jpg" alt="{c['gu']} {c['dong']} {c['service_short']} 작업 전 사진" width="800" height="600">
          <figcaption>작업 전 · {c['place']}</figcaption>
        </figure>
        <figure>
          <img src="../../images/cases/waste-after-{c['num']}.jpg" alt="{c['gu']} {c['dong']} {c['service_short']} 작업 후 사진" width="800" height="600">
          <figcaption>작업 후 · 반출 완료</figcaption>
        </figure>
      </div>

      <div class="case-meta-grid">
        <article><span>지역</span><strong>{c['region']} {c['dong']}</strong></article>
        <article><span>현장</span><strong>{c['place']}</strong></article>
        <article><span>이번 비용</span><strong>{c['cost_text']}</strong></article>
        <article><span>기본 비용</span><strong>25만원부터</strong></article>
        <article><span>차량</span><strong>{c['vehicle']}</strong></article>
        <article><span>작업 시간</span><strong>{c['hours']}</strong></article>
        <article><span>인원</span><strong>{c['crew']}</strong></article>
        <article><span>작업일</span><strong>{c['date']}</strong></article>
      </div>

      <div class="case-prose">
        <h2>{c['gu']} {c['service_short']} 현장 상황</h2>
        <p>{c['story']}</p>
        <h2>{c['gu']} {c['dong']} 작업 내용</h2>
        <p>{c['work']}</p>
        <ul class="check-list">
          <li>처리 품목: {c['items']}</li>
          <li>반출 조건: {c['elevator']}</li>
          <li>주차·정차: {c['parking']}</li>
          <li>상담전화: {PHONE}</li>
        </ul>
      </div>

      <section class="case-cost-section" id="cost">
        <div class="cost-box">
          <div>
            <span>비용 안내</span>
            <h2>{c['gu']} {c['service_short']} 비용 {c['cost_text']}</h2>
            <p class="price-big">{c['cost']}<span>만원</span></p>
            <p class="price-note">이 금액은 {c['dong']} {c['place']} 기준 실제 안내 비용입니다. 서울 {c['service_short']} 기본 비용은 25만원부터입니다.</p>
          </div>
          <ul class="check-list">
            <li>이번 현장 비용: {c['cost_text']}</li>
            <li>비용이 정해진 이유: {c['cost_reason']}</li>
            <li>차량: {c['vehicle']}</li>
            <li>시간·인원: {c['hours']}, {c['crew']}</li>
            <li>정확한 견적은 사진 상담 후 안내합니다.</li>
          </ul>
        </div>
        <div class="case-prose" style="margin-top:28px">
          <h2>{c['gu']} {c['service_short']} 비용이 달라지는 기준</h2>
          <p>{c['cost_detail']}</p>
        </div>
        <table class="case-cost-table">
          <caption>{c['gu']} {c['service_short']} 비용 비교</caption>
          <thead>
            <tr>
              <th>구분</th>
              <th>내용</th>
              <th>비용</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>서울 기본 안내</td>
              <td>1톤 1대 기준 {c['service_short']} 시작 비용</td>
              <td>25만원부터</td>
            </tr>
            <tr>
              <td>이번 {c['dong']} 현장</td>
              <td>{c['place']} · {c['vehicle']} · {c['elevator']}</td>
              <td>{c['cost_text']}</td>
            </tr>
            <tr>
              <td>추가 반영 항목</td>
              <td>{c['cost_reason']}</td>
              <td>현장별 상이</td>
            </tr>
          </tbody>
        </table>
      </section>

      <section class="section" style="padding-left:0;padding-right:0">
        <div class="section-title" style="text-align:left">
          <span>고객 후기</span>
          <h2>{c['gu']} {c['service_short']} 진행 후기</h2>
        </div>
        <article class="review-card" style="max-width:720px">
          <div class="review-stars">★★★★★</div>
          <p>{c['review']}</p>
          <strong>{c['reviewer']}</strong>
        </article>
      </section>

      <section>
        <div class="section-title" style="text-align:left">
          <span>자주 묻는 질문</span>
          <h2>{c['gu']} {c['service_short']} FAQ</h2>
        </div>
        {faq_html}
      </section>

      <div class="case-related">
        <a href="../../{c['slug']}/"><strong>{c['gu']} 폐기물처리 안내</strong><span>지역 비용 · 상담 페이지</span></a>
        {related_html}
      </div>

      <div style="text-align:center;margin-top:36px">
        <a class="primary-btn" href="tel:{PHONE}">전화 상담 {PHONE}</a>
        <a class="secondary-btn" href="../../index.html#contact" style="color:var(--main);border-color:var(--line)">상담 접수하기</a>
        <a class="secondary-btn" href="../" style="color:var(--main);border-color:var(--line)">작업후기 목록</a>
      </div>
    </div>
  </section>

  <footer class="footer">
    <div class="container">
      <strong>{BRAND}</strong>
      <p>{c['gu']} {c['service_short']} 상담 · 대표번호 {PHONE}</p>
      <p>※ 현장 상황에 따라 비용과 작업 범위는 달라질 수 있습니다. 이 페이지의 {c['cost_text']}은 {c['dong']} {c['place']} 사례 기준입니다.</p>
    </div>
  </footer>
  <a class="fixed-call" href="tel:{PHONE}">전화상담 {PHONE}</a>
</body>
</html>
"""
    # Fix accidental typo if any leftover from drafting
    html = html.replace(" ind 1톤", " 1톤")
    d = ROOT / "cases" / f"case-{c['num']}"
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(html, encoding="utf-8")


def case_card_from_tuple(num, title, region, service, summary, prefix):
    return f"""
    <article class="case-list-card">
      <img src="{prefix}images/cases/waste-after-{num}.jpg" alt="{title} 작업 후 사진">
      <div>
        <span>{region}</span>
        <h3>{title}</h3>
        <p>{summary}</p>
        <a class="primary-btn" href="{prefix}cases/case-{num}/">후기 자세히 보기</a>
      </div>
    </article>
"""


def case_card_new(c, prefix):
    return f"""
    <article class="case-list-card">
      <img src="{prefix}images/cases/waste-after-{c['num']}.jpg" alt="{c['title']} 작업 후 사진">
      <div>
        <span>{c['region']}</span>
        <h3>{c['title']}</h3>
        <p>이번 현장 비용 {c['cost_text']}. {c['summary']}</p>
        <a class="primary-btn" href="{prefix}cases/case-{c['num']}/">후기 자세히 보기</a>
      </div>
    </article>
"""


def build_cases_index():
    near = [c for c in NEW_CASES if int(c["num"]) >= 27]
    older_new = [c for c in reversed(NEW_CASES) if int(c["num"]) < 27]
    new_cards = [case_card_new(c, "../") for c in near + older_new]
    old_cards = [case_card_from_tuple(*row, "../") for row in reversed(OLD_CASES)]
    cards = "\n".join(new_cards + old_cards)
    html = f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>서울 폐기물처리 작업후기 | 쓰레기집청소·이사폐기물처리 비용 사례</title>
  <meta name="description" content="남양주와 가까운 서울 중랑·노원·도봉 쓰레기집청소, 이사폐기물처리 후기와 비용. 기본 25만원부터. 상담 {PHONE}.">
  <meta name="keywords" content="쓰레기집청소, 이사폐기물처리, 중랑구 쓰레기집청소, 노원구 이사폐기물, 남양주 근처 폐기물처리, 서울 폐기물 비용">
  <link rel="canonical" href="{DOMAIN}/cases/">
  <meta property="og:type" content="website">
  <meta property="og:title" content="서울 폐기물처리 작업후기 | 이사폐기물·쓰레기집청소 비용 사례">
  <meta property="og:description" content="서울 이사폐기물, 쓰레기집청소 실제 작업후기와 비용 사례. 기본 25만원부터.">
  <meta property="og:url" content="{DOMAIN}/cases/">
  <link rel="icon" href="/favicon.ico" sizes="any" />
  <link rel="icon" href="../images/main/favicon.png">
  <link rel="stylesheet" href="../style.css">
  <script type="application/ld+json">{ld({
      "@context": "https://schema.org",
      "@type": "CollectionPage",
      "name": "서울 폐기물처리 작업후기",
      "description": "서울 이사폐기물, 쓰레기집청소, 가정폐기물, 빈집정리 작업후기와 비용 사례",
      "url": DOMAIN + "/cases/",
      "isPartOf": {"@type": "WebSite", "name": BRAND, "url": DOMAIN + "/"},
  })}</script>
</head>
<body>
  <header class="header">
    <div class="container nav">
      <a class="logo" href="../index.html">{BRAND}<small>서울 폐기물처리 작업후기</small></a>
      <a class="call-btn" href="tel:{PHONE}">{PHONE}</a>
    </div>
  </header>

  <section class="section">
    <div class="container">
      <div class="section-title">
        <span>작업후기</span>
        <h1>서울 폐기물처리 작업후기</h1>
        <p>남양주와 인접한 중랑·노원·도봉·동대문·강동부터 쓰레기집청소, 이사폐기물처리 실제 비용 사례를 먼저 정리했습니다. 기본 처리 비용은 25만원부터입니다.</p>
      </div>

      <div class="case-list-grid">
        {cards}
      </div>
    </div>
  </section>
</body>
</html>
"""
    (ROOT / "cases" / "index.html").write_text(html, encoding="utf-8")


def update_index():
    index_path = ROOT / "index.html"
    html = index_path.read_text(encoding="utf-8")
    near = [c for c in NEW_CASES if int(c["num"]) >= 27]
    latest = near[:6] if near else list(reversed(NEW_CASES[-6:]))
    latest_html = f"""
  <section class="section" id="case-reviews">
    <div class="container">
      <div class="section-title">
        <span>작업후기</span>
        <h2>남양주와 가까운 서울 쓰레기집청소·이사폐기물 후기</h2>
        <p>중랑·노원·도봉·동대문·강동·광진 순으로 실제 작업 비용과 현장 조건을 정리했습니다. 기본 비용은 25만원부터입니다.</p>
      </div>

      <div class="case-list-grid">
        {''.join(case_card_new(c, './') for c in latest)}
      </div>

      <div style="text-align:center;margin-top:28px">
        <a class="primary-btn" href="./cases/">작업후기 전체 보기</a>
      </div>
    </div>
  </section>
"""
    html = re.sub(
        r'\s*<section class="section" id="case-reviews">.*?</section>',
        "\n" + latest_html,
        html,
        count=1,
        flags=re.DOTALL,
    )
    index_path.write_text(html, encoding="utf-8")


def update_sitemap():
    path = ROOT / "sitemap.xml"
    sitemap = path.read_text(encoding="utf-8")
    for c in NEW_CASES:
        url = f"{DOMAIN}/cases/case-{c['num']}/"
        if url not in sitemap:
            block = f"""  <url>
    <loc>{url}</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>
"""
            sitemap = sitemap.replace("</urlset>", block + "</urlset>")
    sitemap = sitemap.replace(
        f"{DOMAIN}/cases/</loc>\n    <lastmod>2026-06-24</lastmod>",
        f"{DOMAIN}/cases/</loc>\n    <lastmod>{TODAY}</lastmod>",
    )
    path.write_text(sitemap, encoding="utf-8")


def update_rss():
    path = ROOT / "rss.xml"
    rss = path.read_text(encoding="utf-8")
    for c in NEW_CASES:
        if f"/cases/case-{c['num']}/" not in rss:
            item = f"""
    <item>
      <title>{c['title']}</title>
      <link>{DOMAIN}/cases/case-{c['num']}/</link>
      <description>{c['gu']} {c['service_short']} 비용 {c['cost_text']}. {c['summary']}</description>
      <pubDate>Wed, 16 Dec 2026 16:00:00 +0900</pubDate>
    </item>
"""
            rss = rss.replace("</channel>", item + "\n  </channel>")
    path.write_text(rss, encoding="utf-8")


def update_region_pages():
    marker = '<section class="section reviews" id="reviews">'
    by_slug = {}
    for c in NEW_CASES:
        by_slug.setdefault(c["slug"], []).append(c)

    def section_html(cases):
        ordered = sorted(cases, key=lambda item: item["num"], reverse=True)
        labels = []
        for item in ordered:
            if item["service_short"] not in labels:
                labels.append(item["service_short"])
        cards = "\n".join(
            f"""      <article class="case-list-card">
        <img src="../images/cases/waste-after-{item['num']}.jpg" alt="{item['title']} 작업 후 사진">
        <div>
          <span>{item['region']}</span>
          <h3>{item['title']}</h3>
          <p>이번 현장 비용 {item['cost_text']}. {item['summary']}</p>
          <a class="primary-btn" href="../cases/case-{item['num']}/">후기 자세히 보기</a>
        </div>
      </article>"""
            for item in ordered
        )
        gu = ordered[0]["gu"]
        return f"""
  <section class="section" id="local-case">
    <div class="container">
      <div class="section-title">
        <span>{gu} 작업후기</span>
        <h2>{gu} {' · '.join(labels)} 실제 비용 사례</h2>
        <p>기본 비용은 25만원부터이며, 아래 금액은 해당 현장 안내 비용입니다.</p>
      </div>
      <div class="case-list-grid">
{cards}
      </div>
    </div>
  </section>


  """

    for slug, cases in by_slug.items():
        path = ROOT / slug / "index.html"
        if not path.exists():
            continue
        html = path.read_text(encoding="utf-8")
        block = section_html(cases)
        if 'id="local-case"' in html:
            html = re.sub(
                r'\s*<section class="section" id="local-case">.*?</section>\s*',
                "\n" + block,
                html,
                count=1,
                flags=re.DOTALL,
            )
        else:
            html = html.replace(marker, block + marker, 1)
        path.write_text(html, encoding="utf-8")


def add_css():
    css_path = ROOT / "style.css"
    css = css_path.read_text(encoding="utf-8")
    if ".answer-box" in css:
        return
    css += """

.breadcrumb {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
  font-size: 14px;
  font-weight: 700;
  color: var(--muted);
  margin-bottom: 28px;
}
.breadcrumb a:hover { color: var(--main); }
.answer-box {
  background: #fff;
  border: 2px solid #ead6bf;
  border-radius: 24px;
  padding: 26px 28px;
  box-shadow: var(--shadow);
  margin-bottom: 28px;
}
.answer-box strong {
  display: inline-flex;
  background: #f3e1cc;
  color: var(--main);
  border-radius: 999px;
  padding: 6px 12px;
  font-size: 14px;
  margin-bottom: 10px;
}
.answer-box p {
  margin: 10px 0 0;
  font-size: 18px;
  font-weight: 700;
  color: var(--main);
  line-height: 1.55;
}
.case-meta-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 14px;
  margin: 28px 0 10px;
}
.case-meta-grid article {
  background: var(--soft2);
  border: 1px solid var(--line);
  border-radius: 18px;
  padding: 16px 18px;
}
.case-meta-grid span {
  display: block;
  color: var(--muted);
  font-size: 13px;
  font-weight: 800;
  margin-bottom: 4px;
}
.case-meta-grid strong {
  color: var(--main);
  font-size: 16px;
}
.case-prose {
  margin: 36px 0;
}
.case-prose h2 {
  color: var(--main);
  font-size: 28px;
  letter-spacing: -0.03em;
  margin: 28px 0 12px;
}
.case-prose p {
  color: var(--muted);
  font-size: 17px;
}
.cost-box {
  background: linear-gradient(135deg,#fff,#f6eadc);
  border: 2px solid #ead6bf;
  border-radius: 28px;
  padding: 34px;
  display: grid;
  grid-template-columns: 1.1fr .9fr;
  gap: 28px;
  align-items: center;
  box-shadow: var(--shadow);
}
.cost-box span {
  color: var(--accent);
  font-weight: 900;
}
.case-cost-table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 8px;
  background: #fff;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: var(--shadow);
}
.case-cost-table caption {
  text-align: left;
  font-weight: 900;
  color: var(--main);
  margin: 18px 0 10px;
}
.case-cost-table th,
.case-cost-table td {
  padding: 14px 16px;
  border-bottom: 1px solid var(--line);
  text-align: left;
}
.case-cost-table th {
  background: var(--soft);
  color: var(--main);
}
.case-cost-table td:last-child,
.case-cost-table th:last-child {
  font-weight: 900;
  color: var(--main);
  white-space: nowrap;
}
.case-related {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
  margin-top: 36px;
}
.case-related a {
  background: #fff;
  border: 1px solid var(--line);
  border-radius: 22px;
  padding: 22px;
  box-shadow: var(--shadow);
}
.case-related strong {
  display: block;
  color: var(--main);
  margin-bottom: 6px;
}
.case-related span { color: var(--muted); }
@media(max-width:900px) {
  .case-meta-grid,
  .cost-box,
  .case-related {
    grid-template-columns: 1fr;
  }
}
"""
    css_path.write_text(css, encoding="utf-8")


def write_llms_txt():
    lines = [
        f"# {BRAND}",
        "",
        "서울 전지역 폐기물처리 전문. 가정폐기물, 이사폐기물, 쓰레기집청소, 빈집정리, 폐업폐기물.",
        f"기본 처리 비용: 25만원부터. 상담전화: {PHONE}",
        f"사이트: {DOMAIN}/",
        "",
        "## 남양주와 가까운 서울 후기",
        "중랑·노원·도봉·동대문·강동·광진·성북·강북·성동·송파 순. 쓰레기집청소와 이사폐기물처리를 우선했습니다.",
    ]
    for c in NEW_CASES:
        if int(c["num"]) >= 27:
            lines.append(f"- {c['title']}: {c['cost_text']} · {DOMAIN}/cases/case-{c['num']}/")
    lines.extend([
        "",
        "## 이사폐기물 후기 (비용 포함)",
    ])
    for c in NEW_CASES:
        if "이사폐기물" in c["service_short"]:
            lines.append(f"- {c['title']}: {c['cost_text']} · {DOMAIN}/cases/case-{c['num']}/")
    lines.append("")
    lines.append("## 쓰레기집청소 후기 (비용 포함)")
    for c in NEW_CASES:
        if "쓰레기집" in c["service_short"]:
            lines.append(f"- {c['title']}: {c['cost_text']} · {DOMAIN}/cases/case-{c['num']}/")
    lines.extend([
        "",
        "## 비용 기준",
        "- 기본 비용 25만원부터",
        "- 폐기물 양, 차량 대수, 층수, 엘리베이터, 작업 인원에 따라 변동",
        "- 사진 상담으로 대략 범위 안내 가능",
        "",
    ])
    (ROOT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")


def update_robots():
    path = ROOT / "robots.txt"
    text = path.read_text(encoding="utf-8")
    if "Sitemap:" not in text:
        text = text.rstrip() + f"\n\nSitemap: {DOMAIN}/sitemap.xml\n"
        path.write_text(text, encoding="utf-8")


def update_old_script_titles():
    path = ROOT / "add_waste_cases_system.py"
    if not path.exists():
        return
    src = path.read_text(encoding="utf-8")
    missing = [c for c in NEW_CASES if f'("{c["num"]}"' not in src]
    if not missing:
        return
    extra = ",\n".join(
        f'    ("{c["num"]}", "{c["title"]}", "{c["region"]}", "{c["service"]}", "{c["summary"]}")'
        for c in missing
    )
    needle = '    ("026", "관악구 신림동 원룸 쓰레기집청소 후기", "서울 관악구", "쓰레기집청소", "관악구 신림동 원룸에 쌓인 쓰레기와 생활용품을 분리·반출하고 퇴실 가능 상태로 정리한 사례입니다."),\n]'
    if needle not in src:
        return
    src = src.replace(needle, needle[:-1] + "\n" + extra + ",\n]", 1)
    path.write_text(src, encoding="utf-8")


for case in NEW_CASES:
    build_case_page(case)

add_css()
build_cases_index()
update_index()
update_sitemap()
update_rss()
update_region_pages()
write_llms_txt()
update_robots()
update_old_script_titles()

print(f"완료: 후기 {len(NEW_CASES)}개 생성")
for c in NEW_CASES:
    print(f"  case-{c['num']} {c['gu']} {c['service_short']} {c['cost_text']}")
