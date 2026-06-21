#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenInvoiceApplyDetail(AlipayModel):
    bill_amount: Optional[str] = None
    bill_no: Optional[str] = None
    invoice_amount: Optional[str] = None
    open_id: Optional[str] = None
    platform_user_id: Optional[str] = None
    platform_user_id_type: Optional[str] = None
    related_bill_no: Optional[str] = None
