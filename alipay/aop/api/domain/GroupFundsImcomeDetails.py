#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupFundsImcomeDetails(AlipayModel):
    amount: Optional[str] = None
    fund_distributions: Optional[str] = None
    payer_id: Optional[str] = None
