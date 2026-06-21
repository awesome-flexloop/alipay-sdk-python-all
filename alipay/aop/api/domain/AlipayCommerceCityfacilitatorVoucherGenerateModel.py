#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCityfacilitatorVoucherGenerateModel(AlipayModel):
    city_code: Optional[str] = None
    site_begin: Optional[str] = None
    site_end: Optional[str] = None
    ticket_num: Optional[str] = None
    ticket_price: Optional[str] = None
    ticket_type: Optional[str] = None
    total_fee: Optional[str] = None
    trade_no: Optional[str] = None
