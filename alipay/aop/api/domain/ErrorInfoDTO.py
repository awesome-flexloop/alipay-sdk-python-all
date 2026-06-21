#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ErrorInfoDTO(AlipayModel):
    contact_user_id: Optional[str] = None
    error_code: Optional[str] = None
    error_message: Optional[str] = None
