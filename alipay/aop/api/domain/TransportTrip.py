#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransportTrip(AlipayModel):
    direction: Optional[str] = None
    end_time: Optional[str] = None
    ext_param: Optional[str] = None
    start_time: Optional[str] = None
