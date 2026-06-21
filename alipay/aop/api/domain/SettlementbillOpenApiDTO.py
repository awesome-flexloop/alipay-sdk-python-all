#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SettlementbillOpenApiDTO(AlipayModel):
    out_biz_no: Optional[str] = None
    settle_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    settlement_bill_no: Optional[str] = None
