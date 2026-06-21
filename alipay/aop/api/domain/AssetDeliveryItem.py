#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetDeliveryAddress import AssetDeliveryAddress
from alipay.aop.api.domain.CCInfo import CCInfo
from alipay.aop.api.domain.LogisticsInfo import LogisticsInfo
from alipay.aop.api.domain.OptionalItemInfo import OptionalItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetDeliveryItem(AlipayModel):
    action_type: Optional[str] = None
    amount: Optional[str] = None
    apply_order_amount: Optional[str] = None
    apply_order_date: Optional[str] = None
    apply_order_id: Optional[str] = None
    asset_resource: Optional[str] = None
    assign_item_id: Optional[str] = None
    assign_out_order_id: Optional[str] = None
    biz_line: Optional[str] = None
    biz_scene: Optional[str] = None
    biz_tag: Optional[str] = None
    biz_type: Optional[str] = None
    code_group_ser_number: Optional[str] = None
    combination_batch_no: Optional[str] = None
    combination_count: Optional[str] = None
    combination_orders: Optional[str] = None
    custom_clearance: Optional[CCInfo] = None
    delivery_assign_order_item_id: Optional[str] = None
    delivery_process_no: Optional[str] = None
    delivery_process_supplier_id: Optional[str] = None
    delivery_process_supplier_name: Optional[str] = None
    delivery_supplier_full_name: Optional[str] = None
    delivery_supplier_id: Optional[str] = None
    delivery_supplier_name: Optional[str] = None
    delivery_type: Optional[str] = None
    ext_info: Optional[str] = None
    from_address: Optional[AssetDeliveryAddress] = None
    gmt_assign: Optional[str] = None
    is_combination_order: Optional[str] = None
    is_kit_pack: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    logistics_info: Optional[LogisticsInfo] = None
    logistics_mode: Optional[str] = None
    memo: Optional[str] = None
    operate_info: Optional[str] = None
    optional_item_flag: Optional[str] = None
    optional_item_infos: Optional[List[OptionalItemInfo]] = None
    ou_code: Optional[str] = None
    ou_name: Optional[str] = None
    out_biz_no: Optional[str] = None
    parent_item_id: Optional[str] = None
    print_data: Optional[str] = None
    priority: Optional[str] = None
    produce_order_item_id: Optional[str] = None
    record_type: Optional[str] = None
    related_children_out_biz_no_count: Optional[str] = None
    related_kit_item_id: Optional[str] = None
    related_kit_item_name: Optional[str] = None
    related_others_out_biz_no: Optional[str] = None
    related_out_biz_no: Optional[str] = None
    related_parent_out_biz_no: Optional[str] = None
    supplier_id: Optional[str] = None
    supplier_name: Optional[str] = None
    to_address: Optional[AssetDeliveryAddress] = None
    urgent_order_flag: Optional[str] = None
    work_process: Optional[str] = None
