#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrafficCardInfo(AlipayModel):
    card_title: Optional[str] = None
    card_use_url: Optional[str] = None
    image_url: Optional[str] = None
    logo_url: Optional[str] = None
