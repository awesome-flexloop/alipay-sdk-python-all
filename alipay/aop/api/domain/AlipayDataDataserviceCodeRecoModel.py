#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceCodeRecoModel(AlipayModel):
    config: Optional[str] = None
    content: Optional[str] = None
    strategy: Optional[str] = None
