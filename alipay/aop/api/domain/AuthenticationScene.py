#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthenticationScene(AlipayModel):
    access_channel: Optional[str] = None
    biz_name: Optional[str] = None
    biz_prod_node: Optional[str] = None
    biz_product: Optional[str] = None
    scene_params: Optional[str] = None
