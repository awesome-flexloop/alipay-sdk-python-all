#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KcpLeadsInfo(AlipayModel):
    buy_tips: Optional[str] = None
    comment_count: Optional[str] = None
    compare_label: Optional[str] = None
    deal_id: Optional[str] = None
    dish_list: Optional[str] = None
    effective_date: Optional[str] = None
    industry_type: Optional[str] = None
    jd_shop_id: Optional[str] = None
    kb_shop_ids: Optional[str] = None
    leads_id: Optional[str] = None
    minus_description: Optional[str] = None
    price_rule: Optional[str] = None
    rating: Optional[str] = None
    sales: Optional[str] = None
    tags: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None
    unvalidate_info: Optional[str] = None
    valitime_info: Optional[str] = None
    ver: Optional[str] = None
