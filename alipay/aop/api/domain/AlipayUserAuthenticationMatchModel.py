#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAuthenticationMatchModel(AlipayModel):
    user_id_1: Optional[str] = None
    user_id_2: Optional[str] = None
