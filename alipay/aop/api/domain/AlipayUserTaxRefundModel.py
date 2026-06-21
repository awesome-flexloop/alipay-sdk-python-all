#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserTaxRefundModel(AlipayModel):
    account_book_id: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    invoice_amount: Optional[str] = None
    qr_code: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_biz_no: Optional[str] = None
    user_name: Optional[str] = None
