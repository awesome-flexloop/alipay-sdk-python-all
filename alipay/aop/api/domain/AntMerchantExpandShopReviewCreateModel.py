#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandShopReviewCreateModel(AlipayModel):
    content_id: Optional[str] = None
    digital_poi_id: Optional[str] = None
    open_id: Optional[str] = None
    pay_time: Optional[str] = None
    review_create_time: Optional[str] = None
    review_images: Optional[str] = None
    review_modify_time: Optional[str] = None
    review_text: Optional[str] = None
    review_videos: Optional[str] = None
    shop_id: Optional[str] = None
    star_level: Optional[str] = None
    star_level_total: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
