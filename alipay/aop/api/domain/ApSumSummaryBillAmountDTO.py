#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApSumSummaryBillAmountDTO(AlipayModel):
    bill_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    checkout_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    confirmed_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    settled_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    settling_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    un_confirmed_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    un_settle_amount: Optional[MultiCurrencyMoneyOpenApi] = None
