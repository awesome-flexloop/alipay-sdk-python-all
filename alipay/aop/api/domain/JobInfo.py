#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JobInfo(AlipayModel):
    address: Optional[str] = None
    age_range: Optional[str] = None
    apply_status: Optional[str] = None
    bonus_desc: Optional[str] = None
    hot_job: Optional[str] = None
    introduction: Optional[str] = None
    job_id: Optional[str] = None
    job_key_tags: Optional[str] = None
    job_name: Optional[str] = None
    job_supplier_code: Optional[str] = None
    job_time_type: Optional[str] = None
    post: Optional[str] = None
    recruit_condition: Optional[str] = None
    salary: Optional[str] = None
    salary_settlement_desc: Optional[str] = None
    sex_range: Optional[str] = None
    simple_desc: Optional[str] = None
