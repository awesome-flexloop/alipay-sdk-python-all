#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubAccountBalanceOpenApiDTO(AlipayModel):
    available_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    balance: Optional[MultiCurrencyMoneyOpenApi] = None
    freeze_amount: Optional[MultiCurrencyMoneyOpenApi] = None
