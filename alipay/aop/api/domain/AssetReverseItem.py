#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetDeliveryAddress import AssetDeliveryAddress
from alipay.aop.api.domain.AssetReverseGoodsItem import AssetReverseGoodsItem
from alipay.aop.api.domain.LogisticsInfo import LogisticsInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetReverseItem(AlipayModel):
    action_type: Optional[str] = None
    apply_order_id: Optional[str] = None
    apply_order_item_id: Optional[str] = None
    asset_reverse_goods_items: Optional[List[AssetReverseGoodsItem]] = None
    assign_item_id: Optional[str] = None
    biz_line: Optional[str] = None
    biz_tag: Optional[str] = None
    count: Optional[str] = None
    ext_info: Optional[str] = None
    from_address: Optional[AssetDeliveryAddress] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    logistics_info: Optional[LogisticsInfo] = None
    original_apply_order_id: Optional[str] = None
    original_apply_order_item_id: Optional[str] = None
    original_deliver_order_id: Optional[str] = None
    original_deliver_order_item_id: Optional[str] = None
    original_delivery_assign_item_id: Optional[str] = None
    original_record_type: Optional[str] = None
    ou_code: Optional[str] = None
    ou_name: Optional[str] = None
    reverse_apply_order_id: Optional[str] = None
    reverse_apply_order_item_id: Optional[str] = None
    reverse_biz_scene: Optional[str] = None
    reverse_type: Optional[str] = None
    supplier_id: Optional[str] = None
    to_address: Optional[AssetDeliveryAddress] = None
