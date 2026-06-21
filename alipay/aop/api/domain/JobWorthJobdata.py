#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JobWorthJobdata(AlipayModel):
    certificate_grant_institution: Optional[str] = None
    certificate_id: Optional[str] = None
    certificate_level: Optional[str] = None
    certificate_name: Optional[str] = None
    certificate_pic_id: Optional[str] = None
    company_name: Optional[str] = None
    degree: Optional[str] = None
    delivery_position_id: Optional[str] = None
    delivery_time: Optional[str] = None
    education_status: Optional[str] = None
    entry_no: Optional[str] = None
    exam_score: Optional[str] = None
    head_pic_id: Optional[str] = None
    intention_city: Optional[str] = None
    intention_city_name: Optional[str] = None
    issue_date: Optional[str] = None
    job_id: Optional[str] = None
    job_name: Optional[str] = None
    ka_job_id: Optional[str] = None
    ka_job_name: Optional[str] = None
    ka_profession_id: Optional[str] = None
    ka_profession_name: Optional[str] = None
    location: Optional[str] = None
    month: Optional[str] = None
    once_token: Optional[str] = None
    profession_id: Optional[str] = None
    profession_name: Optional[str] = None
    salary_max: Optional[str] = None
    salary_min: Optional[str] = None
    salary_unit: Optional[str] = None
    school_name: Optional[str] = None
    skill_name: Optional[str] = None
    start_time: Optional[str] = None
    type: Optional[str] = None
    valid_date_end: Optional[str] = None
    valid_date_start: Optional[str] = None
    verify_status: Optional[str] = None
    work_desc: Optional[str] = None
    work_end_time: Optional[str] = None
    work_place: Optional[str] = None
    work_property: Optional[str] = None
    work_start_time: Optional[str] = None
    year: Optional[str] = None
