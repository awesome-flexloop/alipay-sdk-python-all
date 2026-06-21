#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthorizeLifeApp(AlipayModel):
    life_app_id: Optional[str] = None
    life_app_name: Optional[str] = None
