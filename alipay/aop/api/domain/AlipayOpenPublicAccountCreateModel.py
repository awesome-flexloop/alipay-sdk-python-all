#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicAccountCreateModel(AlipayModel):
    agreement_id: Optional[str] = None
    bind_account_no: Optional[str] = None
    display_name: Optional[str] = None
    from_user_id: Optional[str] = None
    open_id: Optional[str] = None
    real_name: Optional[str] = None
    remark: Optional[str] = None
