#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NOrderTagBindResp(AlipayModel):
    bind_pic: Optional[str] = None
    nfc_url: Optional[str] = None
