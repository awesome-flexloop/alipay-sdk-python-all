#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BankAuthUserInfo(AlipayModel):
    alipay_account_no: Optional[str] = None
    alipay_nick_name: Optional[str] = None
    alipay_out_card_no: Optional[str] = None
    user_cert_no: Optional[str] = None
    user_name: Optional[str] = None
