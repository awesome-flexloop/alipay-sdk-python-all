#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScoreRangeInfoDTO import ScoreRangeInfoDTO
from alipay.aop.api.domain.ShopAreaInfoDTO import ShopAreaInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAntsycmShopdataBatchqueryModel(AlipayModel):
    business_code: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    partner_id: Optional[str] = None
    score_range: Optional[ScoreRangeInfoDTO] = None
    score_type: Optional[str] = None
    shop_area: Optional[List[ShopAreaInfoDTO]] = None
    sort_name: Optional[str] = None
    task_id: Optional[str] = None
    top_num: Optional[str] = None
