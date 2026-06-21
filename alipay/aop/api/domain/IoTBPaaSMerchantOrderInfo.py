#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IoTBPaaSMerchantOrderItemInfo import IoTBPaaSMerchantOrderItemInfo
from alipay.aop.api.domain.IoTBPaaSMerchantOrderRequireInfo import IoTBPaaSMerchantOrderRequireInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IoTBPaaSMerchantOrderInfo(AlipayModel):
    activity_item_list: Optional[List[IoTBPaaSMerchantOrderItemInfo]] = None
    courier_fee: Optional[str] = None
    gender: Optional[str] = None
    order_address: Optional[str] = None
    order_contact: Optional[str] = None
    order_id: Optional[str] = None
    order_item_list: Optional[List[IoTBPaaSMerchantOrderItemInfo]] = None
    order_item_total_quantity: Optional[str] = None
    order_memo: Optional[str] = None
    order_num: Optional[str] = None
    order_price: Optional[str] = None
    order_real_price: Optional[str] = None
    order_time: Optional[str] = None
    order_type: Optional[str] = None
    package_fee: Optional[str] = None
    require_info_list: Optional[List[IoTBPaaSMerchantOrderRequireInfo]] = None
    shop_name: Optional[str] = None
    table_name: Optional[str] = None
    user_name: Optional[str] = None
