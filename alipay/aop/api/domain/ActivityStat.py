#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityStat(AlipayModel):
    contract_count: Optional[str] = None
    finished_count: Optional[str] = None
    lose_efficacy_count: Optional[str] = None
    participator_count: Optional[str] = None
    promising_count: Optional[str] = None
    trade_count: Optional[str] = None
    violated_count: Optional[str] = None
