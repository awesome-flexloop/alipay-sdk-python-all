#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JobWorthPositionInfo(AlipayModel):
    age: Optional[str] = None
    benefit: Optional[str] = None
    certifications: Optional[str] = None
    company_certificate: Optional[str] = None
    company_logo_afts_id: Optional[str] = None
    company_name: Optional[str] = None
    count: Optional[str] = None
    education: Optional[str] = None
    gender: Optional[str] = None
    ka_position_id: Optional[str] = None
    position_desc: Optional[str] = None
    position_id: Optional[str] = None
    position_job_id: Optional[str] = None
    position_job_name: Optional[str] = None
    position_profession_id: Optional[str] = None
    position_property: Optional[str] = None
    position_status: Optional[str] = None
    position_title: Optional[str] = None
    salary_max: Optional[str] = None
    salary_min: Optional[str] = None
    salary_type: Optional[str] = None
    salary_unit: Optional[str] = None
    skill_tag: Optional[str] = None
    skip_url: Optional[str] = None
    work_city: Optional[str] = None
    work_longitude: Optional[str] = None
    work_region: Optional[str] = None
    work_year: Optional[str] = None
