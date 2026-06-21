#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainCloudfundSubaccountQueryModel(AlipayModel):
    account_ext_no: Optional[str] = None
    buyer: Optional[Member] = None
    ext_data: Optional[str] = None
    isv_org_id: Optional[str] = None
