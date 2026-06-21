#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Pariticipant(AlipayModel):
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    name: Optional[str] = None
    settle_in_time: Optional[str] = None
