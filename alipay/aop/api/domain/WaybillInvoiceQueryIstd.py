#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WaybillInvoiceQueryIstd(AlipayModel):
    reason: Optional[str] = None
    shop_no: Optional[str] = None
    waybill_amount: Optional[str] = None
    waybill_invoice_status: Optional[str] = None
    waybill_no: Optional[str] = None
