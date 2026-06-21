#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PersonalityInfoDTO(AlipayModel):
    enum_code: Optional[str] = None
    enum_id: Optional[str] = None
    enum_name: Optional[str] = None
    enum_value_code: Optional[str] = None
    enum_value_name: Optional[str] = None
