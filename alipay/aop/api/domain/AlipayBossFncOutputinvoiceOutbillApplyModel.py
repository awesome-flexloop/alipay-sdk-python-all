#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceApplyOpenApi import InvoiceApplyOpenApi
from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncOutputinvoiceOutbillApplyModel(AlipayModel):
    biz_id: Optional[str] = None
    biz_no: Optional[str] = None
    invoice_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    invoice_applys: Optional[List[InvoiceApplyOpenApi]] = None
    invoice_note: Optional[str] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    render_without_rule: Optional[str] = None
    source: Optional[str] = None
