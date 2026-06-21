#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceElementStatusSyncOpenModel(AlipayModel):
    apply_id: Optional[str] = None
    expense_detail_url: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_no: Optional[str] = None
