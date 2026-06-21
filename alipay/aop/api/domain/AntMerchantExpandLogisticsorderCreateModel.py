#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandLogisticsorderCreateModel(AlipayModel):
    ext_info: Optional[List[OrderExtInfo]] = None
    gmt_pick: Optional[str] = None
    goods_type: Optional[str] = None
    memo: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_biz_type: Optional[str] = None
    price: Optional[str] = None
    receiver_addr: Optional[str] = None
    receiver_area: Optional[str] = None
    receiver_city: Optional[str] = None
    receiver_latitude: Optional[str] = None
    receiver_longitude: Optional[str] = None
    receiver_name: Optional[str] = None
    receiver_phone: Optional[str] = None
    receiver_poi_addr: Optional[str] = None
    receiver_province: Optional[str] = None
    receiver_street: Optional[str] = None
    sender_addr: Optional[str] = None
    sender_area: Optional[str] = None
    sender_city: Optional[str] = None
    sender_latitude: Optional[str] = None
    sender_longitude: Optional[str] = None
    sender_name: Optional[str] = None
    sender_phone: Optional[str] = None
    sender_poi_addr: Optional[str] = None
    sender_province: Optional[str] = None
    sender_street: Optional[str] = None
