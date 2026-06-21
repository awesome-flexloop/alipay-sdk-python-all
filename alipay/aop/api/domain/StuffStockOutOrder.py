#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.StuffStockOutOrderItem import StuffStockOutOrderItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StuffStockOutOrder(AlipayModel):
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    district_code: Optional[str] = None
    district_name: Optional[str] = None
    erp_order: Optional[str] = None
    erp_order_type: Optional[str] = None
    ext_info: Optional[str] = None
    order_items: Optional[List[StuffStockOutOrderItem]] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    receiver_address: Optional[str] = None
    receiver_company: Optional[str] = None
    receiver_name: Optional[str] = None
    receiver_phone: Optional[str] = None
    receiver_zip_code: Optional[str] = None
    sf_order_type: Optional[str] = None
    warehouse_code: Optional[str] = None
