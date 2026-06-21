#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReceiptMerchantExtendInfo(AlipayModel):
    cash_register_id: Optional[str] = None
    cashier_id: Optional[str] = None
    cashier_name: Optional[str] = None
    font_colour: Optional[str] = None
    hot_line: Optional[str] = None
    slogan: Optional[str] = None
    ticket_record_no: Optional[str] = None
    tips: Optional[str] = None
