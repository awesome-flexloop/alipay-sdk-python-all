#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantContractCommonConfirmModel(AlipayModel):
    ext_info: Optional[str] = None
    offer_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    sign_principal_id: Optional[str] = None
    sign_principal_type: Optional[str] = None
