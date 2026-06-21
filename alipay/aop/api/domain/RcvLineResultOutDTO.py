#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RcvLineResultOutDTO(AlipayModel):
    expense_month: Optional[str] = None
    item_name: Optional[str] = None
    line_type: Optional[str] = None
    po_line_num: Optional[str] = None
    quantity: Optional[str] = None
    rcv_date: Optional[str] = None
    rcv_line_id: Optional[str] = None
    rcv_line_num: Optional[str] = None
    received_amount: Optional[str] = None
    received_quantity: Optional[str] = None
