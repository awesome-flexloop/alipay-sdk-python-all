#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoney import MultiCurrencyMoney
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GFAOpenAPITaxInfoDetail(AlipayModel):
    hd_tax_amount: Optional[str] = None
    tax_amount: Optional[MultiCurrencyMoney] = None
    tax_rate: Optional[str] = None
    tax_type: Optional[str] = None
