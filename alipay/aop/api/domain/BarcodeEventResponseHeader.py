#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BarcodeEventResponseHeader(AlipayModel):
    status_code: Optional[str] = None
    status_message: Optional[str] = None
    sub_status_code: Optional[str] = None
