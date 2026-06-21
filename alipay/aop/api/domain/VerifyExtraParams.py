#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VerifyExtraParams(AlipayModel):
    idfa: Optional[str] = None
    imei: Optional[str] = None
    imsi: Optional[str] = None
    oaid: Optional[str] = None
    umid: Optional[str] = None
    utdid: Optional[str] = None
