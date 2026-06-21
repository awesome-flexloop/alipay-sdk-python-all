#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeliverySendGuide(AlipayModel):
    delivery_guide_url: Optional[str] = None
