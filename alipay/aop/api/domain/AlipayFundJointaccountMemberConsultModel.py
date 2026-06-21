#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountMemberConsultModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    business_params: Optional[str] = None
    open_id_list: Optional[str] = None
    user_id_list: Optional[str] = None
