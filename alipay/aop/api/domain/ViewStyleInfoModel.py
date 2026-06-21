#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ViewStyleInfoModel(AlipayModel):
    bg_color: Optional[str] = None
    bg_img: Optional[str] = None
    brand_name: Optional[str] = None
    logo_img: Optional[str] = None
