#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicAccountDeleteModel(AlipayModel):
    agreement_id: Optional[str] = None
    bind_account_no: Optional[str] = None
    from_user_id: Optional[str] = None
    open_id: Optional[str] = None
