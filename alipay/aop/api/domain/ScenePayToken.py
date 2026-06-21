#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScenePayToken(AlipayModel):
    scene_pay_token: Optional[str] = None
    scene_pay_token_type: Optional[str] = None
