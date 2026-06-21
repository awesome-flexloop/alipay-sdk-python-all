#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class McBenefitInfo(AlipayModel):
    benefit_code: Optional[str] = None
    benefit_expire_time: Optional[str] = None
    benefit_name: Optional[str] = None
    benefit_open_time: Optional[str] = None
    benefit_status: Optional[str] = None
    benefit_total_count: Optional[str] = None
    benefit_use_count: Optional[str] = None
