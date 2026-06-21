#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenMarketingActionDTO import OpenMarketingActionDTO
from alipay.aop.api.domain.OpenMarketingItemDTO import OpenMarketingItemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenMarketingRegionDTO(AlipayModel):
    marketing_item_list: Optional[List[OpenMarketingItemDTO]] = None
    region_action_list: Optional[List[OpenMarketingActionDTO]] = None
    region_bg_pic: Optional[str] = None
    region_id: Optional[str] = None
    region_name: Optional[str] = None
    region_position: Optional[str] = None
