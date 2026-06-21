#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BelongGreenMerchantInfo import BelongGreenMerchantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceItemGreenenergySendModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_uid: Optional[str] = None
    belong_merchant_info: Optional[BelongGreenMerchantInfo] = None
    log_id: Optional[str] = None
    merchant_app_id: Optional[str] = None
