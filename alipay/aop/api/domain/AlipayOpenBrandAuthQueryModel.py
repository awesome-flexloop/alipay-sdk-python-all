#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenBrandAuthQueryModel(AlipayModel):
    authorized: Optional[str] = None
    need_app: Optional[str] = None
