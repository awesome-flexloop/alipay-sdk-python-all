#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NearMallBo(AlipayModel):
    attribute: Optional[str] = None
    distance: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    mall_id: Optional[str] = None
    mall_logo: Optional[str] = None
    mall_name: Optional[str] = None
