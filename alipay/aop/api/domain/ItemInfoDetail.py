#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SkuInfoVO import SkuInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemInfoDetail(AlipayModel):
    create_time: Optional[str] = None
    insurance_status: Optional[str] = None
    item_code: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    item_status: Optional[str] = None
    parent_tag_code: Optional[str] = None
    parent_tag_id: Optional[str] = None
    parent_tag_name: Optional[str] = None
    sku_info_list: Optional[SkuInfoVO] = None
    sku_list: Optional[List[SkuInfoVO]] = None
    tag_code: Optional[str] = None
    tag_id: Optional[str] = None
    tag_name: Optional[str] = None
    update_time: Optional[str] = None
