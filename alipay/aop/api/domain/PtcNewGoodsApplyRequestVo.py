#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PtcNewGoodsApplyRequestVo(AlipayModel):
    algorithm_id: Optional[str] = None
    apply_id: Optional[str] = None
    apply_open_id: Optional[str] = None
    apply_status: Optional[str] = None
    apply_user: Optional[str] = None
    business_source: Optional[str] = None
    category: Optional[str] = None
    deleted: Optional[str] = None
    depth: Optional[str] = None
    entity_audit_open_id: Optional[str] = None
    entity_audit_time: Optional[str] = None
    entity_audit_user: Optional[str] = None
    express_number: Optional[str] = None
    finish_open_id: Optional[str] = None
    finish_time: Optional[str] = None
    finish_user: Optional[str] = None
    franchisee_id: Optional[str] = None
    goods_big_type: Optional[str] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    goods_small_type: Optional[str] = None
    goods_upc: Optional[str] = None
    height: Optional[str] = None
    id: Optional[str] = None
    img_info: Optional[str] = None
    info_audit_open_id: Optional[str] = None
    info_audit_time: Optional[str] = None
    info_audit_user: Optional[str] = None
    low_weight_goods: Optional[str] = None
    main_algorithm_id: Optional[str] = None
    merchant_app_id: Optional[str] = None
    merchant_pid: Optional[str] = None
    new_goods_apply_type: Optional[str] = None
    pack_type: Optional[str] = None
    phone: Optional[str] = None
    purchase_link: Optional[str] = None
    reject_msg: Optional[str] = None
    repeat_algorithm_id: Optional[str] = None
    repeat_goods_code: Optional[str] = None
    sample_weight: Optional[str] = None
    sell_goods_type: Optional[str] = None
    standard_goods: Optional[str] = None
    standard_saleable_goods: Optional[str] = None
    transport_type: Optional[str] = None
    weight_goods: Optional[str] = None
    width: Optional[str] = None
