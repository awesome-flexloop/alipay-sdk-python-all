#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpOpporFeedbackModifyModel(AlipayModel):
    expand_result: Optional[str] = None
    isv_pid: Optional[str] = None
    leads_id: Optional[str] = None
    merchant_pid: Optional[str] = None
    oppor_id: Optional[str] = None
    sn: Optional[str] = None
