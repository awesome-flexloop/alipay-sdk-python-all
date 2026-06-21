#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenMarketingActionDTO import OpenMarketingActionDTO
from alipay.aop.api.domain.OpenMarketingBrandDTO import OpenMarketingBrandDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenMarketingItemDTO(AlipayModel):
    benefit_summary: Optional[str] = None
    core_selling_point_desc: Optional[str] = None
    highlight_text_of_benefit_summary: Optional[str] = None
    item_action_list: Optional[List[OpenMarketingActionDTO]] = None
    item_bg_pic: Optional[str] = None
    item_id: Optional[str] = None
    item_logo: Optional[str] = None
    item_name: Optional[str] = None
    item_type: Optional[str] = None
    marketing_brand: Optional[OpenMarketingBrandDTO] = None
