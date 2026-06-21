#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApBillAmtOpenApiResponse(AlipayModel):
    bill_no: Optional[str] = None
    share_amt: Optional[MultiCurrencyMoneyOpenApi] = None
