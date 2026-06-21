#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateParttimejobInfoCreateModel(AlipayModel):
    city_code: Optional[str] = None
    clearing_form: Optional[str] = None
    company_logo: Optional[str] = None
    company_name: Optional[str] = None
    educational_requirements: Optional[str] = None
    features: Optional[str] = None
    gender_requirement: Optional[str] = None
    heat: Optional[str] = None
    height_limit: Optional[str] = None
    industry_attributes: Optional[str] = None
    is_famous: Optional[str] = None
    job_address: Optional[str] = None
    job_category: Optional[str] = None
    job_frequency: Optional[str] = None
    job_id: Optional[str] = None
    job_name: Optional[str] = None
    job_remark: Optional[str] = None
    job_welfare: Optional[str] = None
    need_health: Optional[str] = None
    salary: Optional[str] = None
    skip_url: Optional[str] = None
    status: Optional[str] = None
    working_date: Optional[str] = None
