#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfarmOrnamentResource(AlipayModel):
    resource_for_3_d: Optional[str] = None
    resource_for_spine: Optional[str] = None
    resource_for_static_image: Optional[str] = None
    resource_key: Optional[str] = None
