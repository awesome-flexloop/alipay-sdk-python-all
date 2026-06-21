#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GFAOpenAPIOuterTaxInfoDetail(AlipayModel):
    hd_tax_amount: Optional[str] = None
    tax_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    tax_rate: Optional[str] = None
    tax_type: Optional[str] = None
