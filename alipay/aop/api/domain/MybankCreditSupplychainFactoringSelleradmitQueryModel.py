#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainFactoringSelleradmitQueryModel(AlipayModel):
    business_license_no: Optional[str] = None
    buyer_alipay_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    list_type: Optional[str] = None
    pd_code: Optional[str] = None
    seller_login_id: Optional[str] = None
