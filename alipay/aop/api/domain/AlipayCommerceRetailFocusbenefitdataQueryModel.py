#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRetailFocusbenefitdataQueryModel(AlipayModel):
    area: Optional[str] = None
    digest: Optional[str] = None
    dt_list: Optional[str] = None
    hh_list: Optional[str] = None
    minute_time: Optional[str] = None
    page_index: Optional[str] = None
    page_size: Optional[str] = None
    scene_code: Optional[str] = None
