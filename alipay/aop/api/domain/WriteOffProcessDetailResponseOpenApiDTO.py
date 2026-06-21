#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WriteOffProcessDetailResponseOpenApiDTO(AlipayModel):
    bill_no: Optional[str] = None
    ip_role_id: Optional[str] = None
    opposite_bill_no: Optional[str] = None
    opposite_writeoffable_bill_type: Optional[str] = None
    writeoff_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    writeoffable_bill_type: Optional[str] = None
