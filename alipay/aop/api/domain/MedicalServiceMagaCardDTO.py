#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalServiceMagaCardDTO(AlipayModel):
    desc: Optional[str] = None
    icon_url: Optional[str] = None
    jump_url: Optional[str] = None
    name: Optional[str] = None
    third_service_flag: Optional[str] = None
    title: Optional[str] = None
