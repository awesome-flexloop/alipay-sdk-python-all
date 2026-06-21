#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIotdeviceChangeModifyModel(AlipayModel):
    device_sn: Optional[str] = None
    gmt_created: Optional[str] = None
    order_id: Optional[str] = None
    policy_type: Optional[str] = None
    settled_alipay_id: Optional[str] = None
    shop_address: Optional[str] = None
    shop_city: Optional[str] = None
    shop_district: Optional[str] = None
    shop_industry: Optional[str] = None
    shop_latitude: Optional[str] = None
    shop_linkman_mobile: Optional[str] = None
    shop_linkman_name: Optional[str] = None
    shop_longitude: Optional[str] = None
    shop_name: Optional[str] = None
    shop_open_time: Optional[str] = None
    shop_province: Optional[str] = None
    signed_alipay_id: Optional[str] = None
    supplier_sn: Optional[str] = None
