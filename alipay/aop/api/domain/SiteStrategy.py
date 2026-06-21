#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SiteStrategy(AlipayModel):
    distance: Optional[str] = None
    market_screen_biz_type: Optional[str] = None
    site_num: Optional[str] = None
    sn_black_list: Optional[str] = None
    sn_white_list: Optional[str] = None
