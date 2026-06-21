#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BelongGreenMerchantInfo import BelongGreenMerchantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceGreenItemenergySendModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_uid: Optional[str] = None
    belong_merchant_info: Optional[BelongGreenMerchantInfo] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    industry_type: Optional[str] = None
    order_link: Optional[str] = None
    qr_code_id: Optional[str] = None
    scan_time: Optional[str] = None
