#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CustomCard(AlipayModel):
    card_body: Optional[str] = None
    card_id: Optional[str] = None
