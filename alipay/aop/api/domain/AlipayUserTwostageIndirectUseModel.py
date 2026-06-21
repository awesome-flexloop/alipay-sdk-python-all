#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserTwostageIndirectUseModel(AlipayModel):
    dynamic_id: Optional[str] = None
    org_pid: Optional[str] = None
    pay_smid: Optional[str] = None
    sence_no: Optional[str] = None
    source_pid: Optional[str] = None
