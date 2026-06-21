#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceApplyDetail(AlipayModel):
    bill_no: Optional[str] = None
    biz_fund_type: Optional[str] = None
    invoice_amount: Optional[str] = None
