#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CoverageLiability(AlipayModel):
    compensation_times: Optional[str] = None
    deductible: Optional[str] = None
    liability_desc: Optional[str] = None
    liability_name: Optional[str] = None
    liability_no: Optional[str] = None
    sum_insured: Optional[str] = None
    wait_period_day: Optional[str] = None
    wait_period_end: Optional[str] = None
