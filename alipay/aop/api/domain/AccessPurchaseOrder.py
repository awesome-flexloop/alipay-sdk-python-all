#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccessPurchaseOrder(AlipayModel):
    apply_date: Optional[str] = None
    asset_item_id: Optional[str] = None
    asset_order_id: Optional[str] = None
    asset_purchase_id: Optional[str] = None
    city: Optional[str] = None
    count: Optional[str] = None
    create_date: Optional[str] = None
    district: Optional[str] = None
    is_produce: Optional[str] = None
    province: Optional[str] = None
    receiver_address: Optional[str] = None
    receiver_mobile: Optional[str] = None
    receiver_name: Optional[str] = None
    stuff_attr_name: Optional[str] = None
    stuff_material: Optional[str] = None
    stuff_size: Optional[str] = None
    stuff_type: Optional[str] = None
    template_id: Optional[str] = None
    template_name: Optional[str] = None
