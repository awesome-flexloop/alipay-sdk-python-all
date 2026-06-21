#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApeRecommendStrategy(AlipayModel):
    fatigue_click_interval: Optional[str] = None
    fatigue_expose_interval: Optional[str] = None
    scatter_brand_window_size: Optional[str] = None
    scatter_cate_level: Optional[str] = None
    scatter_cate_window_size: Optional[str] = None
    target_tendency_attr: Optional[str] = None
