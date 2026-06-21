#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CourseItemRiskVO(AlipayModel):
    audit_time: Optional[str] = None
    problem_pic: Optional[str] = None
    remark: Optional[str] = None
    risk_name: Optional[str] = None
