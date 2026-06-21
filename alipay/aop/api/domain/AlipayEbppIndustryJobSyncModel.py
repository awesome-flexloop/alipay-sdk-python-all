#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JobAddress import JobAddress
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryJobSyncModel(AlipayModel):
    academic_require: Optional[str] = None
    address: Optional[JobAddress] = None
    age: Optional[str] = None
    certifications: Optional[str] = None
    count: Optional[str] = None
    employer_name: Optional[str] = None
    employer_type: Optional[str] = None
    expired_date: Optional[str] = None
    gender: Optional[str] = None
    hire_status: Optional[str] = None
    iot_status: Optional[str] = None
    job_detail: Optional[str] = None
    job_detail_url: Optional[str] = None
    job_features: Optional[str] = None
    job_name: Optional[str] = None
    job_tags: Optional[str] = None
    job_type: Optional[str] = None
    job_worth_req: Optional[str] = None
    out_job_id: Optional[str] = None
    part_time_mode: Optional[str] = None
    pay_period: Optional[str] = None
    priority: Optional[str] = None
    salary: Optional[str] = None
    start_date: Optional[str] = None
    work_online: Optional[str] = None
    working_years: Optional[str] = None
