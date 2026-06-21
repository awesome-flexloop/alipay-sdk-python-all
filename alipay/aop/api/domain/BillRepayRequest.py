#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyVO import MultiCurrencyMoneyVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BillRepayRequest(AlipayModel):
    repay_amt: Optional[MultiCurrencyMoneyVO] = None
