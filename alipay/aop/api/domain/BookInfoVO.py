#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BookInfoVO(AlipayModel):
    book_time: Optional[str] = None
    out_item_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    patient_id: Optional[str] = None
    patient_name: Optional[str] = None
    pay_method: Optional[str] = None
    vaccine_dose: Optional[str] = None
