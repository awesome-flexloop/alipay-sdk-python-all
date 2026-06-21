#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileDetectItemProblemDTO(AlipayModel):
    item_desc: Optional[str] = None
    item_type: Optional[str] = None
    status: Optional[str] = None
