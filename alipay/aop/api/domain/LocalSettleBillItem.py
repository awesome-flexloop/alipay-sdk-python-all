#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LocalSettleBillItem(AlipayModel):
    alipay_discount_amount: Optional[str] = None
    category_name: Optional[str] = None
    certificate_id: Optional[str] = None
    certificate_serial_no: Optional[str] = None
    certificate_status: Optional[str] = None
    direction_type_en: Optional[str] = None
    gmt_create: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    mini_app_id: Optional[str] = None
    mvirtual_amount: Optional[str] = None
    order_id: Optional[str] = None
    original_price: Optional[str] = None
    out_shop_id: Optional[str] = None
    out_shop_name: Optional[str] = None
    settle_account_loginid_bank: Optional[str] = None
    settle_account_type: Optional[str] = None
    settle_amount: Optional[str] = None
    settle_batch_no: Optional[str] = None
    settle_gmt: Optional[str] = None
    settle_shop_id: Optional[str] = None
    settle_shop_name: Optional[str] = None
    total_cash: Optional[str] = None
    trade_no: Optional[str] = None
    trade_order_scene_desc: Optional[str] = None
    use_order_no: Optional[str] = None
    use_time: Optional[str] = None
    use_trade_no: Optional[str] = None
