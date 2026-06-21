#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ContractSignArea import ContractSignArea
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractUserInfo(AlipayModel):
    cert_no: Optional[str] = None
    open_id: Optional[str] = None
    sign_area: Optional[ContractSignArea] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
