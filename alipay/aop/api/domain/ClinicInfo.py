#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ClinicInfo(AlipayModel):
    appointment_time: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    clinic_category: Optional[str] = None
    department: Optional[str] = None
    district_code: Optional[str] = None
    district_name: Optional[str] = None
    hospital_address: Optional[str] = None
    hospital_name: Optional[str] = None
    medical_record_url_list: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
