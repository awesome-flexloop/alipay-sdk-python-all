#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnswerModel(AlipayModel):
    extra: Optional[str] = None
    item_id: Optional[str] = None
    option_id: Optional[str] = None
