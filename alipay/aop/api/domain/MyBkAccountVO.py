#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MyBkAccountVO(AlipayModel):
    account_ext_no: Optional[str] = None
    account_fip_branch_code: Optional[str] = None
    account_fip_code: Optional[str] = None
    account_fip_name: Optional[str] = None
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    alipay_open_id: Optional[str] = None
    available: Optional[str] = None
    bank_card_category: Optional[str] = None
    card_holder_name: Optional[str] = None
    grant_channel: Optional[str] = None
    refuse_code: Optional[str] = None
