#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SamePersonContent(AlipayModel):
    cur_account_login_id: Optional[str] = None
    pay_account_login_id: Optional[str] = None
    pay_account_nick_name: Optional[str] = None
