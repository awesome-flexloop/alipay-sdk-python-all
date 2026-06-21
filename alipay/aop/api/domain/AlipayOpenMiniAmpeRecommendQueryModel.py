#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AmpeDeviceInfo import AmpeDeviceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniAmpeRecommendQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    device_id: Optional[str] = None
    device_info: Optional[AmpeDeviceInfo] = None
    open_id: Optional[str] = None
    product_id: Optional[str] = None
    req_no: Optional[str] = None
    user_id: Optional[str] = None
