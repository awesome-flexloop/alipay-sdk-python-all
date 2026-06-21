#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccountModelDTO(AlipayModel):
    account_logon_id: Optional[str] = None
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
