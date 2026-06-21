#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiContentContentcountSetModel(AlipayModel):
    content_id: Optional[str] = None
    num: Optional[str] = None
    scene_code: Optional[str] = None
