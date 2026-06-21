#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JobAddress import JobAddress
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryRecruitJobSyncModel(AlipayModel):
    academic_require: Optional[str] = None
    address_info: Optional[JobAddress] = None
    age: Optional[str] = None
    client_job_url: Optional[str] = None
    employee_welfare: Optional[str] = None
    employer_name: Optional[str] = None
    employer_type: Optional[str] = None
    gender: Optional[str] = None
    graduation_time: Optional[str] = None
    hire_open_id: Optional[str] = None
    hire_status: Optional[str] = None
    hire_user_id: Optional[str] = None
    hire_user_mobile: Optional[str] = None
    hire_user_name: Optional[str] = None
    job_detail: Optional[str] = None
    job_end_time: Optional[str] = None
    job_name: Optional[str] = None
    job_off_reason: Optional[str] = None
    job_type: Optional[str] = None
    out_hire_user_id: Optional[str] = None
    out_job_id: Optional[str] = None
    part_time_mode: Optional[str] = None
    performance_bonus: Optional[str] = None
    recruit_count: Optional[str] = None
    salary_max: Optional[str] = None
    salary_min: Optional[str] = None
    salary_unit: Optional[str] = None
    server_job_url: Optional[str] = None
    source: Optional[str] = None
    work_end_date: Optional[str] = None
    work_end_time: Optional[str] = None
    work_require: Optional[str] = None
    work_start_date: Optional[str] = None
    work_start_time: Optional[str] = None
    working_years: Optional[str] = None
