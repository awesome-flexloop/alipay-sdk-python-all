#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelPoiQueryModel(AlipayModel):
    global_shop_id: Optional[str] = None
    poi_id: Optional[str] = None
    poi_task_sub_type: Optional[str] = None
