#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PenaltyAmount import PenaltyAmount
from alipay.aop.api.domain.PenaltyPercent import PenaltyPercent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CancelRule(AlipayModel):
    penalty_amounts: Optional[List[PenaltyAmount]] = None
    penalty_percent: Optional[PenaltyPercent] = None
    penalty_type: Optional[str] = None
    rule_end_time: Optional[str] = None
    rule_start_time: Optional[str] = None
