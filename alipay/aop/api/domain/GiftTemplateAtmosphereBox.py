#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GiftTemplateAtmosphereBox(AlipayModel):
    atmosphere_gif_url: Optional[str] = None
    atmosphere_plus_url: Optional[str] = None
    atmosphere_type: Optional[str] = None
    atmosphere_url: Optional[str] = None
