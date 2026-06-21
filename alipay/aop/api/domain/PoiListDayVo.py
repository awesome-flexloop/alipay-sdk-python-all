#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PoiInfoVo import PoiInfoVo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PoiListDayVo(AlipayModel):
    day: Optional[str] = None
    poi_info_vo_list: Optional[List[PoiInfoVo]] = None
