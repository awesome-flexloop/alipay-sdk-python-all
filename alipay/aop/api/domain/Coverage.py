#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CoverageLiability import CoverageLiability
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Coverage(AlipayModel):
    coverage_liability_list: Optional[List[CoverageLiability]] = None
    coverage_name: Optional[str] = None
    coverage_no: Optional[str] = None
    effect_end_time: Optional[str] = None
    effect_start_time: Optional[str] = None
    main_coverage: Optional[str] = None
    premium: Optional[str] = None
    status: Optional[str] = None
    sum_insured: Optional[str] = None
