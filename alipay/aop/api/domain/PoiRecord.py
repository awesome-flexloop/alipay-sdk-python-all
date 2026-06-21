#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PoiRecord(AlipayModel):
    img_url: Optional[str] = None
    tag: Optional[str] = None
    title: Optional[str] = None
    via_flag: Optional[str] = None
