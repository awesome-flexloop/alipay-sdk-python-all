#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudResumeEducationExperience(AlipayModel):
    degree: Optional[str] = None
    education_status: Optional[str] = None
    finish_school_month: Optional[str] = None
    finish_school_year: Optional[str] = None
    in_school_month: Optional[str] = None
    in_school_year: Optional[str] = None
    location: Optional[str] = None
    major: Optional[str] = None
    month: Optional[str] = None
    school_name: Optional[str] = None
    tong_zhao: Optional[str] = None
    year: Optional[str] = None
