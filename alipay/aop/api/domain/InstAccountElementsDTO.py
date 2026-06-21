#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AdvanceElementsDTO import AdvanceElementsDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstAccountElementsDTO(AlipayModel):
    advance_elements: Optional[AdvanceElementsDTO] = None
    inst_id: Optional[str] = None
    sub_account_name: Optional[str] = None
    sub_account_type: Optional[str] = None
