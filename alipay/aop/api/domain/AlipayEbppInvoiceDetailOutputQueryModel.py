#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceDetailOutputQueryModel(AlipayModel):
    invoice_code: Optional[str] = None
    invoice_no: Optional[str] = None
    open_id: Optional[str] = None
    scene: Optional[str] = None
    skip_expense_progress_sync: Optional[str] = None
    user_id: Optional[str] = None
