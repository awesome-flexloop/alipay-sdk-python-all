#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeUnifiedsettleInstorderQueryModel(AlipayModel):
    amount_range_end: Optional[str] = None
    amount_range_start: Optional[str] = None
    date_range_end: Optional[str] = None
    date_range_start: Optional[str] = None
    order_id: Optional[str] = None
    payer_card_no: Optional[str] = None
    payer_inst_id: Optional[str] = None
    product_code: Optional[str] = None
    size: Optional[str] = None
    status: Optional[str] = None
