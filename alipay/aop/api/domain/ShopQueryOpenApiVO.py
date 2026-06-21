#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AddressInfo import AddressInfo
from alipay.aop.api.domain.ComplexBusinessTime import ComplexBusinessTime
from alipay.aop.api.domain.ShopBusinessTime import ShopBusinessTime
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopQueryOpenApiVO(AlipayModel):
    business_address: Optional[AddressInfo] = None
    business_time: Optional[List[ShopBusinessTime]] = None
    contact_mobile: Optional[str] = None
    contact_phone: Optional[str] = None
    new_business_time: Optional[List[ComplexBusinessTime]] = None
    new_shop_category: Optional[str] = None
    shop_category: Optional[str] = None
    shop_id: Optional[str] = None
    shop_info_status: Optional[str] = None
    shop_name: Optional[str] = None
    shop_status: Optional[str] = None
    shop_type: Optional[str] = None
    store_id: Optional[str] = None
