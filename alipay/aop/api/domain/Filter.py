#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LabelContext import LabelContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Filter(AlipayModel):
    context: Optional[LabelContext] = None
    template: Optional[str] = None
