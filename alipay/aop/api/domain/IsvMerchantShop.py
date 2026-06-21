#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AlipayMerchantInfo import AlipayMerchantInfo
from alipay.aop.api.domain.MerchantShopAddress import MerchantShopAddress
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IsvMerchantShop(AlipayModel):
    address: Optional[MerchantShopAddress] = None
    device_type: Optional[str] = None
    merchant_info: Optional[AlipayMerchantInfo] = None
    merchant_phone: Optional[str] = None
    out_shop_id: Optional[str] = None
    out_shop_name: Optional[str] = None
