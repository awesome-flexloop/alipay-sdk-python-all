#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateBannerDTO(AlipayModel):
    banner_img: Optional[str] = None
    banner_url: Optional[str] = None
