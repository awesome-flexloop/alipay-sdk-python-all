#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BusinessHoursInfo import BusinessHoursInfo
from alipay.aop.api.domain.CateringStoreDeliveryInfo import CateringStoreDeliveryInfo
from alipay.aop.api.domain.ExtraInfo import ExtraInfo
from alipay.aop.api.domain.StoreAddressInfo import StoreAddressInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CateringStoreInfo(AlipayModel):
    business_hours: Optional[BusinessHoursInfo] = None
    delivery_info: Optional[CateringStoreDeliveryInfo] = None
    per_consumption: Optional[str] = None
    shop_id: Optional[str] = None
    store_address_info: Optional[StoreAddressInfo] = None
    store_city: Optional[str] = None
    store_extra_info: Optional[List[ExtraInfo]] = None
    store_id: Optional[str] = None
    store_name: Optional[str] = None
    store_phone: Optional[str] = None
