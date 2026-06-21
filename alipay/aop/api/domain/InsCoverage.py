#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsCoverage(AlipayModel):
    coverage_name: Optional[str] = None
    coverage_no: Optional[str] = None
    effect_end_time: Optional[str] = None
    effect_start_time: Optional[str] = None
    iop: Optional[str] = None
    iop_premium: Optional[str] = None
    premium: Optional[str] = None
    sum_insured: Optional[str] = None
