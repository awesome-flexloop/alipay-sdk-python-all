#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpExecuteDefendantInfo(AlipayModel):
    case_no: Optional[str] = None
    case_register_date: Optional[str] = None
    case_state: Optional[str] = None
    execution_court: Optional[str] = None
    performed_name: Optional[str] = None
    zxbd: Optional[str] = None
    zzjgdm: Optional[str] = None
