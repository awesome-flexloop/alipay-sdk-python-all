#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiProductInfoOrder(AlipayModel):
    amt: Optional[MultiCurrencyMoneyOpenApi] = None
    product_name: Optional[str] = None
    tax_exclusive_amt: Optional[MultiCurrencyMoneyOpenApi] = None
