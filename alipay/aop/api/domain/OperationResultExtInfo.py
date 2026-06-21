#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OperationResultExtInfo(AlipayModel):
    activation_time: Optional[str] = None
    device_no: Optional[str] = None
