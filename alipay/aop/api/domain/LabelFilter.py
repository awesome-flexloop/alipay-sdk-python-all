#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LabelFilter(AlipayModel):
    column_name: Optional[str] = None
    op: Optional[str] = None
    values: Optional[str] = None
