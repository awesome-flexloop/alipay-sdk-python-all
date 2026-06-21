#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationContentQueryModel(AlipayModel):
    booth: Optional[str] = None
    channel: Optional[str] = None
    city_code: Optional[str] = None
    content_id_str: Optional[str] = None
    ext_params: Optional[str] = None
    open_id: Optional[str] = None
    page_number: Optional[str] = None
    page_size: Optional[str] = None
    scene: Optional[str] = None
    touch_point: Optional[str] = None
    user_id: Optional[str] = None
