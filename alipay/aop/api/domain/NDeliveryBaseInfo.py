#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NDeliveryBaseInfo(AlipayModel):
    n_delivery_begin_time: Optional[str] = None
    n_delivery_end_time: Optional[str] = None
    n_delivery_name: Optional[str] = None
