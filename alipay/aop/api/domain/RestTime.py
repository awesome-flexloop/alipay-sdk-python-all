#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RestTime(AlipayModel):
    ext_param: Optional[str] = None
    rest_end_time: Optional[str] = None
    rest_spot: Optional[str] = None
    rest_start_time: Optional[str] = None
    rest_time: Optional[str] = None
