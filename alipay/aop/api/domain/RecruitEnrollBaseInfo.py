#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecruitEnrollBaseInfo(AlipayModel):
    create_time: Optional[str] = None
    enroll_id: Optional[str] = None
    plan_id: Optional[str] = None
    status: Optional[str] = None
    status_description: Optional[str] = None
