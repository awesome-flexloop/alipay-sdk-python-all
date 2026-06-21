#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantContractCommonCancelModel(AlipayModel):
    contract_no: Optional[str] = None
    sign_principal_id: Optional[str] = None
