#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TasteMethod(AlipayModel):
    taste_id: Optional[str] = None
    taste_name: Optional[str] = None
