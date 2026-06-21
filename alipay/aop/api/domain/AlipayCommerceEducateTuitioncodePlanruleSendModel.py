#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateTuitioncodePlanruleSendModel(AlipayModel):
    allot_type: Optional[str] = None
    execute_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    period: Optional[str] = None
    setting_type: Optional[str] = None
    smid: Optional[str] = None
