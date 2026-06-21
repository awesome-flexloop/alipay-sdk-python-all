#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TravelScene import TravelScene
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingDataSceneTravelGetModel(AlipayModel):
    biz_info: Optional[TravelScene] = None
    ext_info: Optional[str] = None
    out_request_no: Optional[str] = None
    scene_type: Optional[str] = None
    user_id: Optional[str] = None
