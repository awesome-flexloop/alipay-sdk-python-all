#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAntlbsCrowdMatchModel(AlipayModel):
    crowd_code: Optional[str] = None
    scene_code: Optional[str] = None
    uid: Optional[str] = None
    uid_type: Optional[str] = None
