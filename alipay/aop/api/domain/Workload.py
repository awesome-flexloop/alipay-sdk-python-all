#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Workload(AlipayModel):
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    job_code: Optional[str] = None
    job_name: Optional[str] = None
    level_code: Optional[str] = None
    level_name: Optional[str] = None
    months: Optional[str] = None
    packages: Optional[str] = None
    person_day: Optional[str] = None
    persons: Optional[str] = None
    price: Optional[str] = None
    price_type: Optional[str] = None
    project_code: Optional[str] = None
    remark: Optional[str] = None
    site_code: Optional[str] = None
    site_name: Optional[str] = None
    total_price: Optional[str] = None
    work_efficiency: Optional[str] = None
