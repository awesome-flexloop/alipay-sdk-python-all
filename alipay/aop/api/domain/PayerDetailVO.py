#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AccountDTO import AccountDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayerDetailVO(AlipayModel):
    account: Optional[AccountDTO] = None
    pay_mode: Optional[str] = None
    payer_amount: Optional[str] = None
    payer_currency: Optional[str] = None
