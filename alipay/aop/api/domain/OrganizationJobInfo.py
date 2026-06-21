#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrganizationJobInfo(AlipayModel):
    academic_require: Optional[str] = None
    age: Optional[str] = None
    brand_logo: Optional[str] = None
    brand_name: Optional[str] = None
    city_code: Optional[str] = None
    count: Optional[str] = None
    employer_cert_no: Optional[str] = None
    employer_name: Optional[str] = None
    geo: Optional[str] = None
    job_detail_url: Optional[str] = None
    job_features: Optional[str] = None
    job_id: Optional[str] = None
    job_name: Optional[str] = None
    job_type: Optional[str] = None
    job_type_name: Optional[str] = None
    partner_name: Optional[str] = None
    pay_period: Optional[str] = None
    salary: Optional[str] = None
    work_nature: Optional[str] = None
    working_years: Optional[str] = None
