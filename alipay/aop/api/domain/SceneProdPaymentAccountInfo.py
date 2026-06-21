#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneProdPaymentAccountInfo(AlipayModel):
    account_ext_no: Optional[str] = None
    account_fip_code: Optional[str] = None
    account_fip_name: Optional[str] = None
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    amt: Optional[str] = None
    bank_card_category: Optional[str] = None
    card_holder_name: Optional[str] = None
    ext_card_type: Optional[str] = None
    ext_info: Optional[str] = None
    inst_out_code: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    loan_type: Optional[str] = None
    payment_mark: Optional[str] = None
    seq_no: Optional[str] = None
