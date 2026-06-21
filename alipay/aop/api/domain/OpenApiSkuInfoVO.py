#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiAwardTotalInfoVO import OpenApiAwardTotalInfoVO
from alipay.aop.api.domain.OpenApiUserDetailInfo import OpenApiUserDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiSkuInfoVO(AlipayModel):
    award_total_info_vo: Optional[OpenApiAwardTotalInfoVO] = None
    desc: Optional[str] = None
    max_count: Optional[str] = None
    name: Optional[str] = None
    share_desc: Optional[str] = None
    share_info: Optional[List[OpenApiUserDetailInfo]] = None
    sku_detail_url: Optional[str] = None
    sku_get_url: Optional[str] = None
    sku_id: Optional[str] = None
    sku_img: Optional[str] = None
    sku_state: Optional[str] = None
    sku_type: Optional[str] = None
