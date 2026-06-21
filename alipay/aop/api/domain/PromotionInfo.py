#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromotionInfo(AlipayModel):
    brand_name: Optional[str] = None
    collected: Optional[str] = None
    collected_count: Optional[str] = None
    detail_url: Optional[str] = None
    icon_url: Optional[str] = None
    main_image_url: Optional[str] = None
    out_prize_id: Optional[str] = None
    promotion_id: Optional[str] = None
    title: Optional[str] = None
    using_condition: Optional[str] = None
    using_scope: Optional[str] = None
    valid_date_from: Optional[str] = None
    valid_date_to: Optional[str] = None
    valid_time_text: Optional[str] = None
    voucher_usage_status: Optional[str] = None
