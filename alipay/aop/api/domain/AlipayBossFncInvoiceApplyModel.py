#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInvoiceApplyModel(AlipayModel):
    biz_id: Optional[str] = None
    biz_no: Optional[str] = None
    invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice_type: Optional[str] = None
    memo: Optional[str] = None
    mthtly_bill_nos: Optional[str] = None
    operator: Optional[str] = None
    out_biz_type: Optional[str] = None
