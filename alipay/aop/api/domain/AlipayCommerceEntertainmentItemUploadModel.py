#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEntertainmentItemUploadModel(AlipayModel):
    biz_scene: Optional[str] = None
    enable: Optional[str] = None
    item_desc: Optional[str] = None
    item_extended_info: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    item_url: Optional[str] = None
    pic_file_id: Optional[str] = None
    pic_source_url: Optional[str] = None
    pricing_type: Optional[str] = None
    promote_point: Optional[str] = None
    promote_price: Optional[str] = None
    promote_price_mode: Optional[str] = None
    remain_inventory: Optional[str] = None
    rule_id: Optional[str] = None
    service_category: Optional[str] = None
    tags: Optional[str] = None
    total_inventory: Optional[str] = None
    unit_price: Optional[str] = None
    valid_time_end: Optional[str] = None
    valid_time_start: Optional[str] = None
