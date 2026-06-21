#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpVerdictPartiesInfo(AlipayModel):
    judgment_result: Optional[str] = None
    legal_representative: Optional[str] = None
    name: Optional[str] = None
    other_roles: Optional[str] = None
    roles: Optional[str] = None
    type: Optional[str] = None
