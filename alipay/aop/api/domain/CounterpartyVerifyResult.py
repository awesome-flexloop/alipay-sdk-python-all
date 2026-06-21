#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CounterpartyInfo import CounterpartyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CounterpartyVerifyResult(AlipayModel):
    ent_list: Optional[List[CounterpartyInfo]] = None
    is_match_risk_list: Optional[str] = None
