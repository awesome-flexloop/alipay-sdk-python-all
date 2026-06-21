#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApeGenericItem(AlipayModel):
    attribute: Optional[str] = None
    id: Optional[str] = None
    row_type: Optional[str] = None
    status: Optional[str] = None
