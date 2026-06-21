#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoEprintActionNotifyModel(AlipayModel):
    eprint_sign: Optional[str] = None
    machine_code: Optional[str] = None
    oauth_type: Optional[str] = None
    order_id: Optional[str] = None
    push_time: Optional[str] = None
    state: Optional[str] = None
