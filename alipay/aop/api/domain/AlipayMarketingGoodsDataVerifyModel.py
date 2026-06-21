#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingGoodsDataVerifyModel(AlipayModel):
    action_type: Optional[str] = None
    biz_no: Optional[str] = None
    entity_info: Optional[str] = None
    scene_code: Optional[str] = None
