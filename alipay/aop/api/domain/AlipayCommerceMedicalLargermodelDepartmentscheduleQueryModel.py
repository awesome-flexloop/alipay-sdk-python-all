#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExtractItemScoreInfo import ExtractItemScoreInfo
from alipay.aop.api.domain.FilterItem import FilterItem
from alipay.aop.api.domain.RegisterDate import RegisterDate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalLargermodelDepartmentscheduleQueryModel(AlipayModel):
    channel: Optional[str] = None
    chat_id: Optional[str] = None
    city_code_list: Optional[str] = None
    district_code_list: Optional[str] = None
    downgrade_flag: Optional[str] = None
    extract_item_score_info: Optional[ExtractItemScoreInfo] = None
    filter_item: Optional[FilterItem] = None
    hos_grade_list: Optional[str] = None
    hos_institution_code_list: Optional[str] = None
    hos_name_list: Optional[str] = None
    hos_uniq_code_list: Optional[str] = None
    hospital_depart_name_list: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    open_id: Optional[str] = None
    order_prop: Optional[str] = None
    page_key: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    province_code_list: Optional[str] = None
    query: Optional[str] = None
    register_date: Optional[RegisterDate] = None
    scene_code: Optional[str] = None
    second_page_key: Optional[str] = None
    univ_department_name_list: Optional[str] = None
    user_city_code: Optional[str] = None
    user_id: Optional[str] = None
    user_province_code: Optional[str] = None
