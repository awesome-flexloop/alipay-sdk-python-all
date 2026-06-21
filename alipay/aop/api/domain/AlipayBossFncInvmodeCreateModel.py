#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncInvmodeCreateModel(AlipayModel):
    ar_no: Optional[str] = None
    inst_id: Optional[str] = None
    invoice_mode: Optional[str] = None
    ip_role_id: Optional[str] = None
