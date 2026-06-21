#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiTradeItemBuyModel(AlipayModel):
    buyer_phone_number: Optional[str] = None
    buyer_user_name: Optional[str] = None
    craftsman_id: Optional[str] = None
    current_price: Optional[str] = None
    ext_info: Optional[str] = None
    item_id: Optional[str] = None
    original_price: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_id: Optional[str] = None
    quantity: Optional[str] = None
    reserve_end_time: Optional[str] = None
    reserve_start_time: Optional[str] = None
    shop_id: Optional[str] = None
