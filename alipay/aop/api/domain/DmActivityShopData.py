#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DmActivityShopData(AlipayModel):
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    one_day_click_persons: Optional[str] = None
    one_day_click_times: Optional[str] = None
    one_day_exposure_times: Optional[str] = None
    shop_id: Optional[str] = None
    total_click_persons: Optional[str] = None
    total_click_times: Optional[str] = None
    total_exposure_times: Optional[str] = None
