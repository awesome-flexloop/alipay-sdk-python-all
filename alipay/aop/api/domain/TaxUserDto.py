#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TaxUserNameDto import TaxUserNameDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaxUserDto(AlipayModel):
    payee_user_open_id: Optional[str] = None
    user_id: Optional[str] = None
    user_login_id: Optional[str] = None
    user_name: Optional[TaxUserNameDto] = None
