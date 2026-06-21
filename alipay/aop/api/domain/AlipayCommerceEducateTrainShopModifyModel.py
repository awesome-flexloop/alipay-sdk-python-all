#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ShopAddressInfo import ShopAddressInfo
from alipay.aop.api.domain.ShopMerchantInfo import ShopMerchantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateTrainShopModifyModel(AlipayModel):
    address_info: Optional[ShopAddressInfo] = None
    applet_appid: Optional[str] = None
    biz_type: Optional[str] = None
    desc: Optional[str] = None
    income_account: Optional[str] = None
    merchant_info: Optional[ShopMerchantInfo] = None
    name: Optional[str] = None
    out_shop_id: Optional[str] = None
    pic: Optional[str] = None
    service_phone: Optional[str] = None
    shop_id: Optional[str] = None
    source_type: Optional[str] = None
    url: Optional[str] = None
