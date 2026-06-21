#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SummaryInvoiceBillOpenDTO(AlipayModel):
    bill_no: Optional[str] = None
    biz_out_no: Optional[str] = None
    buyer_open_id: Optional[str] = None
    buyer_user_id: Optional[str] = None
    pay_type: Optional[str] = None
    related_pay_no: Optional[str] = None
