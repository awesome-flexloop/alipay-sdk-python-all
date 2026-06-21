#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentLiveAdvanceModifyModel(AlipayModel):
    alipay_advance_id: Optional[str] = None
    alipay_public_id: Optional[str] = None
    live_advance_time: Optional[str] = None
    live_title: Optional[str] = None
