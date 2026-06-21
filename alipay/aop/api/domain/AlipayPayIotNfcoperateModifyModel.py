#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayIotNfcoperateModifyModel(AlipayModel):
    end_time: Optional[str] = None
    offline: Optional[str] = None
    operator: Optional[str] = None
    plan_id: Optional[str] = None
    start_time: Optional[str] = None
