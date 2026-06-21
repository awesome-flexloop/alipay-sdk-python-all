#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessInfoRequest(AlipayModel):
    end_time: Optional[str] = None
    place_name: Optional[str] = None
    place_type: Optional[str] = None
    sn: Optional[str] = None
    start_time: Optional[str] = None
    url: Optional[str] = None
