#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryJobOrganizationQueryModel(AlipayModel):
    academic_require: Optional[str] = None
    cert_num: Optional[str] = None
    city_code: Optional[str] = None
    device_id: Optional[str] = None
    device_id_type: Optional[str] = None
    geo: Optional[str] = None
    job_types: Optional[str] = None
    mobile: Optional[str] = None
    open_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    salary_max: Optional[str] = None
    salary_min: Optional[str] = None
    search_word: Optional[str] = None
    sort_type: Optional[str] = None
    user_id: Optional[str] = None
    work_nature: Optional[str] = None
    working_years: Optional[str] = None
