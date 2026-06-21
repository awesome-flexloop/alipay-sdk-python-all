#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ButtonObject import ButtonObject
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicMenuCreateModel(AlipayModel):
    button: Optional[List[ButtonObject]] = None
    type: Optional[str] = None
