#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberWalletBalanceDetailVO(AlipayModel):
    benefit_amount: Optional[str] = None
    principal_amount: Optional[str] = None
    trade_amount: Optional[str] = None
    trade_no: Optional[str] = None
    trade_time: Optional[str] = None
    trade_type: Optional[str] = None
