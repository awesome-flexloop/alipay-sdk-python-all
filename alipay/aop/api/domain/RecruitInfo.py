#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecruitInfo(AlipayModel):
    end_time: Optional[str] = None
    exclude_constraint_shops: Optional[str] = None
    plan_id: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
