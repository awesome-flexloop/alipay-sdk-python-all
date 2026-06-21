#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LabelFilter import LabelFilter
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LabelContext(AlipayModel):
    a: Optional[LabelFilter] = None
