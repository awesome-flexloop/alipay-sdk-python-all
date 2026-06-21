#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SearchOrderBrandDetail import SearchOrderBrandDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchOrderDetailDataBrandItems(AlipayModel):
    biz_id: Optional[str] = None
    box_status: Optional[str] = None
    brand_box_keywords: Optional[str] = None
    brand_detail_list: Optional[List[SearchOrderBrandDetail]] = None
    brand_template_id: Optional[str] = None
    channel: Optional[str] = None
    merchant_type: Optional[str] = None
    template_id: Optional[str] = None
