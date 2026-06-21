#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OptionalItemInfo import OptionalItemInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetProduceItem(AlipayModel):
    action_type: Optional[str] = None
    apply_date: Optional[str] = None
    apply_order_id: Optional[str] = None
    asset_pic_url: Optional[str] = None
    asset_resource: Optional[str] = None
    assign_item_id: Optional[str] = None
    biz_line: Optional[str] = None
    biz_tag: Optional[str] = None
    biz_type: Optional[str] = None
    city: Optional[str] = None
    code_group_flag: Optional[str] = None
    combination_batch_no: Optional[str] = None
    combination_count: Optional[str] = None
    combination_orders: Optional[str] = None
    count: Optional[str] = None
    create_date: Optional[str] = None
    data_version: Optional[str] = None
    district: Optional[str] = None
    is_combination_order: Optional[str] = None
    is_kit_pack: Optional[str] = None
    logistics_code: Optional[str] = None
    logistics_mode: Optional[str] = None
    logistics_name: Optional[str] = None
    logistics_no: Optional[str] = None
    memo: Optional[str] = None
    optional_item_flag: Optional[str] = None
    optional_item_infos: Optional[List[OptionalItemInfo]] = None
    ou_code: Optional[str] = None
    ou_name: Optional[str] = None
    parent_template_id: Optional[str] = None
    postcode: Optional[str] = None
    print_data: Optional[str] = None
    priority: Optional[str] = None
    produce_order: Optional[str] = None
    produce_supplier_full_name: Optional[str] = None
    produce_supplier_id: Optional[str] = None
    produce_supplier_name: Optional[str] = None
    produce_type: Optional[str] = None
    province: Optional[str] = None
    receiver_address: Optional[str] = None
    receiver_mobile: Optional[str] = None
    receiver_name: Optional[str] = None
    related_children_out_biz_no_count: Optional[str] = None
    related_kit_item_id: Optional[str] = None
    related_kit_item_name: Optional[str] = None
    related_others_out_biz_no: Optional[str] = None
    related_out_biz_no: Optional[str] = None
    related_parent_out_biz_no: Optional[str] = None
    supplier_pid: Optional[str] = None
    template_id: Optional[str] = None
    template_name: Optional[str] = None
    urgent_order_flag: Optional[str] = None
    work_process: Optional[str] = None
