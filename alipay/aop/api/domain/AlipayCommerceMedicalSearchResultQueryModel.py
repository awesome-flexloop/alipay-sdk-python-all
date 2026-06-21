#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KeyInfo import KeyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalSearchResultQueryModel(AlipayModel):
    account: Optional[str] = None
    account_type: Optional[str] = None
    channel_code: Optional[str] = None
    city_code: Optional[str] = None
    consultation_hours: Optional[str] = None
    department_id: Optional[str] = None
    doctor_tag: Optional[str] = None
    hos_category: Optional[str] = None
    hos_character: Optional[str] = None
    hos_grade: Optional[str] = None
    hos_tag: Optional[str] = None
    hospital_grade: Optional[str] = None
    key_list: Optional[List[KeyInfo]] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    price: Optional[str] = None
    query: Optional[str] = None
    reception_speed: Optional[str] = None
    scene_code: Optional[str] = None
    search_type: Optional[str] = None
    service: Optional[str] = None
    sort_condition: Optional[str] = None
    title: Optional[str] = None
    user_city_code: Optional[str] = None
    user_latitude: Optional[str] = None
    user_longitude: Optional[str] = None
    user_province_code: Optional[str] = None
