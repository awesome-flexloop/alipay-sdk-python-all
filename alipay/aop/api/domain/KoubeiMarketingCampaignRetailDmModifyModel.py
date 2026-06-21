#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingCampaignRetailDmModifyModel(AlipayModel):
    action_url: Optional[str] = None
    activity_end_time: Optional[str] = None
    activity_start_time: Optional[str] = None
    brief: Optional[str] = None
    campaign_end_time: Optional[str] = None
    campaign_type: Optional[str] = None
    content_id: Optional[str] = None
    coupon_type: Optional[str] = None
    description: Optional[str] = None
    ext_info: Optional[str] = None
    image_id: Optional[str] = None
    item_brand: Optional[str] = None
    item_category: Optional[str] = None
    item_code: Optional[str] = None
    item_name: Optional[str] = None
    member_only: Optional[str] = None
    shop_ids: Optional[str] = None
    thumbnail_image_id: Optional[str] = None
