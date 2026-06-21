#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdvanceElementsDTO(AlipayModel):
    advance_account_no: Optional[str] = None
    advance_account_type: Optional[str] = None
    advance_user_id: Optional[str] = None
    auto_advance: Optional[str] = None
