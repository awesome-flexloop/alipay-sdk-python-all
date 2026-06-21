#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpLabelContent(AlipayModel):
    label_category: Optional[str] = None
    label_code: Optional[str] = None
    label_definition: Optional[str] = None
    label_emotion: Optional[str] = None
    label_name: Optional[str] = None
    label_value: Optional[str] = None
