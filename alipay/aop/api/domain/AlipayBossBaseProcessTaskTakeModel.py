#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossBaseProcessTaskTakeModel(AlipayModel):
    memo: Optional[str] = None
    node: Optional[str] = None
    operator_id: Optional[str] = None
    operator_work_no: Optional[str] = None
    puid: Optional[str] = None
