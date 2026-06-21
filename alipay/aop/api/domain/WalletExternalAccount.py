#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WalletExternalAccount(AlipayModel):
    external_account_no: Optional[str] = None
    external_account_type: Optional[str] = None
    status: Optional[str] = None
