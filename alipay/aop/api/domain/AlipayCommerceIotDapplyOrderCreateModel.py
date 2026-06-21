#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DeviceApplyOrderItemDto import DeviceApplyOrderItemDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotDapplyOrderCreateModel(AlipayModel):
    applicant_mobile: Optional[str] = None
    applicant_name: Optional[str] = None
    applicant_pid: Optional[str] = None
    applicant_type: Optional[str] = None
    apply_amount: Optional[str] = None
    asset_apply_type: Optional[str] = None
    creator: Optional[str] = None
    device_apply_order_item_models: Optional[List[DeviceApplyOrderItemDto]] = None
    ext_info: Optional[str] = None
    item_mall_id: Optional[str] = None
    memo: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_pid: Optional[str] = None
    scene_code: Optional[str] = None
    scene_name: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    source_code: Optional[str] = None
