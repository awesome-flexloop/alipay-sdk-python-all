#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitInfo(AlipayModel):
    benefit_info_id: Optional[str] = None
    benefit_name: Optional[str] = None
    benefit_name_cn: Optional[str] = None
    benefit_type: Optional[str] = None
    dispatch_dt: Optional[str] = None
    end_dt: Optional[str] = None
    start_dt: Optional[str] = None
    status: Optional[str] = None
