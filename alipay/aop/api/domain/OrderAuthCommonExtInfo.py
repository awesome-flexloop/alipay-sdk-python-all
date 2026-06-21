#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderAuthCommonExtInfo(AlipayModel):
    plate_no: Optional[str] = None
    request_channel: Optional[str] = None
