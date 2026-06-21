#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderDevice import OrderDevice
from alipay.aop.api.domain.OrderShop import OrderShop
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIotdeviceApplyUploadModel(AlipayModel):
    agent_alipay_id: Optional[str] = None
    apply_amount: Optional[str] = None
    apply_type: Optional[str] = None
    devices: Optional[List[OrderDevice]] = None
    ext_info: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    item_id: Optional[str] = None
    mall_item_id: Optional[str] = None
    mall_name: Optional[str] = None
    memo: Optional[str] = None
    operated_alipay_id: Optional[str] = None
    order_id: Optional[str] = None
    order_status: Optional[str] = None
    policy_type: Optional[str] = None
    receiver_address: Optional[str] = None
    receiver_city: Optional[str] = None
    receiver_district: Optional[str] = None
    receiver_mobile: Optional[str] = None
    receiver_name: Optional[str] = None
    receiver_province: Optional[str] = None
    settled_alipay_id: Optional[str] = None
    shop: Optional[OrderShop] = None
    signed_alipay_id: Optional[str] = None
