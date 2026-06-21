#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationContentApplyModel(AlipayModel):
    booth: Optional[str] = None
    channel: Optional[str] = None
    city_code: Optional[str] = None
    content_id_str: Optional[str] = None
    ext_params: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    scene: Optional[str] = None
    touch_point: Optional[str] = None
    user_id: Optional[str] = None
