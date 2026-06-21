#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RealtimeQcDialog(AlipayModel):
    begin_time: Optional[str] = None
    dialog_id: Optional[str] = None
    owner_type: Optional[str] = None
    text: Optional[str] = None
