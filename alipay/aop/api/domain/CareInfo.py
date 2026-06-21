#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CareInfo(AlipayModel):
    bed_card_photo_url_list: Optional[str] = None
    city_name: Optional[str] = None
    department: Optional[str] = None
    district_name: Optional[str] = None
    external_caregiver: Optional[str] = None
    hospital_address: Optional[str] = None
    hospital_name: Optional[str] = None
    inpatient_date: Optional[str] = None
    province_name: Optional[str] = None
    service_days: Optional[str] = None
    service_start_time: Optional[str] = None
