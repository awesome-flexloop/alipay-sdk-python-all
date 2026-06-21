#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayCodecQrcodecacheAddModel(AlipayModel):
    compress: Optional[str] = None
    json: Optional[str] = None
    key: Optional[str] = None
    time: Optional[str] = None
    value: Optional[str] = None
