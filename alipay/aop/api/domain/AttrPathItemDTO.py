#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AttrPathItemDTO(AlipayModel):
    code: Optional[str] = None
    real_name: Optional[str] = None
    type: Optional[str] = None
    view_name: Optional[str] = None
