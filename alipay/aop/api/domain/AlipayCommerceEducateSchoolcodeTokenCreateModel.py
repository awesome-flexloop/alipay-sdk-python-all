#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateSchoolcodeTokenCreateModel(AlipayModel):
    cert_no: Optional[str] = None
    school_std_code: Optional[str] = None
    student_cert_no: Optional[str] = None
    student_cert_type: Optional[str] = None
    student_name: Optional[str] = None
