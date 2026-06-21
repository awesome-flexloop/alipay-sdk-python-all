#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceYuntaskRankstatisticsQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    hunter_id: Optional[str] = None
    hunter_open_id: Optional[str] = None
    merchant_pid: Optional[str] = None
    page: Optional[str] = None
    page_size: Optional[str] = None
    rank_range: Optional[str] = None
    shop_id: Optional[str] = None
    sort_type: Optional[str] = None
    task_template_id: Optional[str] = None
