#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialAntcommonwealDonateConsumeSyncModel(AlipayModel):
    alipay_trade_no: Optional[str] = None
    currency: Optional[str] = None
    ext_info: Optional[str] = None
    gmt_trade_finished: Optional[str] = None
    open_id: Optional[str] = None
    out_merchant_id: Optional[str] = None
    platform_trade_no: Optional[str] = None
    product_code: Optional[str] = None
    scene_code: Optional[str] = None
    seller_user_id: Optional[str] = None
    source: Optional[str] = None
    trade_amount: Optional[str] = None
    user_id: Optional[str] = None
