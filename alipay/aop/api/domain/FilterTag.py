#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FilterTag(AlipayModel):
    code: Optional[str] = None
    filter_items: Optional[str] = None
