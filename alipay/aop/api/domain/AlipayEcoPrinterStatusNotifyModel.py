#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoPrinterStatusNotifyModel(AlipayModel):
    eprint_sign: Optional[str] = None
    machine_code: Optional[str] = None
    oauth_type: Optional[str] = None
    online: Optional[str] = None
    push_time: Optional[str] = None
