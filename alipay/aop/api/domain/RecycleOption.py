#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleOption(AlipayModel):
    option_code: Optional[str] = None
    option_name: Optional[str] = None
    relation_id: Optional[str] = None
