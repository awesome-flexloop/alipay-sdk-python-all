#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceTreeapitenthRainystestQueryModel(AlipayModel):
    demo: Optional[str] = None
    demo_boolean: Optional[str] = None
