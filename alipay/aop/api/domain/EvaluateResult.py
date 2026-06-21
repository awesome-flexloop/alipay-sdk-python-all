#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LoadInfoNode import LoadInfoNode
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EvaluateResult(AlipayModel):
    actual_energy: Optional[str] = None
    estimate_profit: Optional[str] = None
    evaluate_adjustment: Optional[List[LoadInfoNode]] = None
    evaluate_load: Optional[List[LoadInfoNode]] = None
    ratio: Optional[str] = None
    real_energy: Optional[str] = None
    real_load: Optional[str] = None
    response_end_time: Optional[str] = None
    response_start_time: Optional[str] = None
    target_energy: Optional[str] = None
    target_load: Optional[str] = None
