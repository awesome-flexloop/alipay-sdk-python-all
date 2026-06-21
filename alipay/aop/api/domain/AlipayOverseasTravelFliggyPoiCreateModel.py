#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FliggyPoiInfo import FliggyPoiInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelFliggyPoiCreateModel(AlipayModel):
    data_version: Optional[str] = None
    ext_info: Optional[str] = None
    global_shop_id: Optional[str] = None
    poi_data: Optional[FliggyPoiInfo] = None
    request_id: Optional[str] = None
    task_subtype: Optional[str] = None
