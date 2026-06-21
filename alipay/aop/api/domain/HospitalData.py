#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HospitalData(AlipayModel):
    country_key_department: Optional[str] = None
    hospital_addr: Optional[str] = None
    hospital_alias: Optional[str] = None
    hospital_city: Optional[str] = None
    hospital_district: Optional[str] = None
    hospital_grade: Optional[str] = None
    hospital_id: Optional[str] = None
    hospital_lat: Optional[str] = None
    hospital_lgt: Optional[str] = None
    hospital_logo: Optional[str] = None
    hospital_name: Optional[str] = None
    hospital_optag: Optional[str] = None
    hospital_province: Optional[str] = None
    hospital_standard_code: Optional[str] = None
    hospital_tel: Optional[str] = None
    hospital_type: Optional[str] = None
    hospital_work_time: Optional[str] = None
    key_department: Optional[str] = None
    province_key_department: Optional[str] = None
