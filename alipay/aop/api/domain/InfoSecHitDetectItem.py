#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InfoSecHitDetectItem(AlipayModel):
    detect_resource_level: Optional[str] = None
    detect_type_code: Optional[str] = None
    hit_content: Optional[str] = None
    hit_detect_resource: Optional[str] = None
