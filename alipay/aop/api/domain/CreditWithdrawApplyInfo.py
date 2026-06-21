#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditWithdrawApplyInfo(AlipayModel):
    alipay_pay_no: Optional[str] = None
    amount: Optional[str] = None
    out_biz_no: Optional[str] = None
