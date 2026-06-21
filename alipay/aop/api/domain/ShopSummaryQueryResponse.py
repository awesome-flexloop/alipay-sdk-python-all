#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShopCategoryInfo import ShopCategoryInfo
from alipay.aop.api.domain.ShopCommentInfo import ShopCommentInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopSummaryQueryResponse(AlipayModel):
    address: Optional[str] = None
    branch_shop_name: Optional[str] = None
    brand_name: Optional[str] = None
    business_time: Optional[str] = None
    category_infos: Optional[List[ShopCategoryInfo]] = None
    city_code: Optional[str] = None
    district_code: Optional[str] = None
    ext_info: Optional[str] = None
    gmt_create: Optional[str] = None
    is_show: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    main_image: Optional[str] = None
    main_shop_name: Optional[str] = None
    per_pay: Optional[str] = None
    pic_coll: Optional[str] = None
    province_code: Optional[str] = None
    shop_comment_info: Optional[ShopCommentInfo] = None
    shop_id: Optional[str] = None
    shop_type: Optional[str] = None
    status: Optional[str] = None
