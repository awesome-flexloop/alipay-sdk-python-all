#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JobAddress import JobAddress
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryJobDailySyncModel(AlipayModel):
    academic_require: Optional[str] = None
    address: Optional[JobAddress] = None
    age: Optional[str] = None
    count: Optional[str] = None
    employer_name: Optional[str] = None
    employer_type: Optional[str] = None
    expired_date: Optional[str] = None
    gender: Optional[str] = None
    hire_status: Optional[str] = None
    job_detail: Optional[str] = None
    job_detail_url: Optional[str] = None
    job_features: Optional[str] = None
    job_name: Optional[str] = None
    job_requires: Optional[str] = None
    job_type: Optional[str] = None
    out_job_id: Optional[str] = None
    part_time_mode: Optional[str] = None
    pay_period: Optional[str] = None
    salary: Optional[str] = None
    source: Optional[str] = None
    start_date: Optional[str] = None
    work_interval_end: Optional[str] = None
    work_interval_start: Optional[str] = None
    work_online: Optional[str] = None
    working_years: Optional[str] = None
