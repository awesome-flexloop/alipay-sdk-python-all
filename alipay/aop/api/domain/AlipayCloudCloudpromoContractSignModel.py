#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoContractSignModel(AlipayModel):
    apdid_token: Optional[str] = None
    contract_id: Optional[str] = None
    customer_id: Optional[str] = None
    logon_id: Optional[str] = None
    role_type: Optional[str] = None
    sign_pic: Optional[str] = None
    source_id: Optional[str] = None
