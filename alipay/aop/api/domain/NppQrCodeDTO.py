#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NppQrCodeDTO(AlipayModel):
    code_color: Optional[str] = None
    code_intro: Optional[str] = None
    code_no: Optional[str] = None
    code_status: Optional[str] = None
    code_value: Optional[str] = None
