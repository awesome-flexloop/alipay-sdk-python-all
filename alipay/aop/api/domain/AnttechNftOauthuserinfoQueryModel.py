#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftOauthuserinfoQueryModel(AlipayModel):
    access_token: Optional[str] = None
    req_msg_id: Optional[str] = None
    scope: Optional[str] = None
