#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpcDeliveryInfo(AlipayModel):
    display_name: Optional[str] = None
    id: Optional[str] = None
    post_fee: Optional[str] = None
