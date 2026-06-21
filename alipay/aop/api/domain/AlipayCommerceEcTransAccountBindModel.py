#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcTransAccountBindModel(AlipayModel):
    account_book_id: Optional[str] = None
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    enterprise_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    participant_login_id: Optional[str] = None
