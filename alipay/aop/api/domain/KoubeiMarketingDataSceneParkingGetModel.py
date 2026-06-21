#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ParkingScene import ParkingScene
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingDataSceneParkingGetModel(AlipayModel):
    biz_info: Optional[ParkingScene] = None
    ext_info: Optional[str] = None
    out_request_no: Optional[str] = None
    scene_type: Optional[str] = None
    user_id: Optional[str] = None
