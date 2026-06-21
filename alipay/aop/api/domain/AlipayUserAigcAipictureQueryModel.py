#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAigcAipictureQueryModel(AlipayModel):
    alipay_order_id: Optional[str] = None
    image_id: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    retry_count: Optional[str] = None
    trace_id: Optional[str] = None
    user_id: Optional[str] = None
