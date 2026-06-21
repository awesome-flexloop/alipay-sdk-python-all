#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniAmpeQrcodeCreateModel(AlipayModel):
    biz_scene: Optional[str] = None
    device_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    page: Optional[str] = None
    product_id: Optional[str] = None
    query: Optional[str] = None
