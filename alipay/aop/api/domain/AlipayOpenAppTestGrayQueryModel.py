#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppTestGrayQueryModel(AlipayModel):
    buy_open_id: Optional[str] = None
    city_id: Optional[str] = None
    latitude: Optional[str] = None
    uid: Optional[str] = None
