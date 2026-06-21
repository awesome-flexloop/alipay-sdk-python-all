#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemSkuInfoDTO import ItemSkuInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemDetailInfoDTO(AlipayModel):
    create_time: Optional[str] = None
    insurance: Optional[str] = None
    item_code: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    sku_info_list: Optional[List[ItemSkuInfoDTO]] = None
    status: Optional[str] = None
    tag_code: Optional[str] = None
    tag_id: Optional[str] = None
    tag_name: Optional[str] = None
    update_time: Optional[str] = None
