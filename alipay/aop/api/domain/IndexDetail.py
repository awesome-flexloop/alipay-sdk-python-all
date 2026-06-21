#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndexDetail(AlipayModel):
    area_code: Optional[str] = None
    area_name: Optional[str] = None
    city_ranking: Optional[str] = None
    county_ranking: Optional[str] = None
    id: Optional[str] = None
    index_val: Optional[str] = None
    period: Optional[str] = None
