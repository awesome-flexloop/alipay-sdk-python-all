#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessParams(AlipayModel):
    actual_order_time: Optional[str] = None
    buyer_memo: Optional[str] = None
    campus_card: Optional[str] = None
    card_type: Optional[str] = None
    enterprise_pay_amount: Optional[str] = None
    enterprise_pay_info: Optional[str] = None
    force_pwd: Optional[str] = None
    good_taxes: Optional[str] = None
    mc_create_trade_ip: Optional[str] = None
    priority_unfreeze_asset: Optional[str] = None
    tiny_app_merchant_biz_type: Optional[str] = None
