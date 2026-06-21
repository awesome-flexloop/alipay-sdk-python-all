#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ServiceTimeInfo import ServiceTimeInfo
from alipay.aop.api.domain.ShopServiceItem import ShopServiceItem
from alipay.aop.api.domain.ShopStaffInfo import ShopStaffInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandStoreShopserviceModifyModel(AlipayModel):
    is_valid: Optional[str] = None
    name: Optional[str] = None
    notify_phone: Optional[str] = None
    out_biz_no: Optional[str] = None
    service_desc: Optional[str] = None
    service_items: Optional[List[ShopServiceItem]] = None
    service_time: Optional[ServiceTimeInfo] = None
    shop_id: Optional[str] = None
    shop_service_id: Optional[str] = None
    shop_staffs: Optional[List[ShopStaffInfo]] = None
    sku_id: Optional[str] = None
    store_open_id: Optional[str] = None
