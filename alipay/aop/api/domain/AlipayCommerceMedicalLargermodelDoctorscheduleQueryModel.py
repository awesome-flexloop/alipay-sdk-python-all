#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FilterItem import FilterItem
from alipay.aop.api.domain.RegisterDate import RegisterDate
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalLargermodelDoctorscheduleQueryModel(AlipayModel):
    channel: Optional[str] = None
    chat_id: Optional[str] = None
    doctor_inner_id: Optional[str] = None
    downgrade_flag: Optional[str] = None
    filter_item: Optional[FilterItem] = None
    hospital_name: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    open_id: Optional[str] = None
    page_key: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    register_date: Optional[RegisterDate] = None
    scene_code: Optional[str] = None
    second_page_key: Optional[str] = None
    univ_department_name: Optional[str] = None
    user_city_code: Optional[str] = None
    user_id: Optional[str] = None
    user_province_code: Optional[str] = None
