#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserIntentionInfo(AlipayModel):
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    expect_job_code: Optional[str] = None
    expect_job_type: Optional[str] = None
    expect_salary_max: Optional[str] = None
    expect_salary_min: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    work_nature: Optional[str] = None
