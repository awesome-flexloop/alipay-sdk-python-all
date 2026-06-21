#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EntityEnterpriseInfo(AlipayModel):
    name: Optional[str] = None
    uscc: Optional[str] = None
