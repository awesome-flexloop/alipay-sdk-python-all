#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateTuitioncodeMonitorCreateModel(AlipayModel):
    bank_type: Optional[str] = None
    login_account: Optional[str] = None
    out_apply_id: Optional[str] = None
    parent_no: Optional[str] = None
