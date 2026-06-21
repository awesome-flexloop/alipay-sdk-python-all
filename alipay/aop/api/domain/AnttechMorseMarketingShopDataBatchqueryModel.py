#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScoreRangeInfo import ScoreRangeInfo
from alipay.aop.api.domain.ShopAreaInfo import ShopAreaInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechMorseMarketingShopDataBatchqueryModel(AlipayModel):
    bussiness_code: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    score_range: Optional[ScoreRangeInfo] = None
    score_type: Optional[str] = None
    shop_area: Optional[List[ShopAreaInfo]] = None
    sort_name: Optional[str] = None
    task_id: Optional[str] = None
    top_num: Optional[str] = None
