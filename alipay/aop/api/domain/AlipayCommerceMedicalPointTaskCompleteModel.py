#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalPointTaskCompleteModel(AlipayModel):
    biz_time: Optional[str] = None
    kz_info: Optional[str] = None
    open_id: Optional[str] = None
    out_idem_id: Optional[str] = None
    source: Optional[str] = None
    task_id: Optional[str] = None
    user_id: Optional[str] = None
