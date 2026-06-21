#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsLiability import InsLiability
from alipay.aop.api.domain.InsSumInsured import InsSumInsured
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsProdCoverage(AlipayModel):
    coverage_desc: Optional[str] = None
    coverage_name: Optional[str] = None
    coverage_no: Optional[str] = None
    is_fixed_period: Optional[str] = None
    liabilities: Optional[List[InsLiability]] = None
    periods: Optional[str] = None
    sum_insured: Optional[InsSumInsured] = None
