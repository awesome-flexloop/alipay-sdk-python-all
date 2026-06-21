#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerContractAcceptCreateModel(AlipayModel):
    biz_principal_id: Optional[str] = None
    biz_principal_type: Optional[str] = None
    contract_no: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
