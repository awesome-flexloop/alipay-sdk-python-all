#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceAmountInfo(AlipayModel):
    bill_amount: Optional[str] = None
    biz_app_id: Optional[str] = None
    currency: Optional[str] = None
    invoiced_amount: Optional[str] = None
    oid: Optional[str] = None
    real_amount: Optional[str] = None
    uninvoice_amount: Optional[str] = None
