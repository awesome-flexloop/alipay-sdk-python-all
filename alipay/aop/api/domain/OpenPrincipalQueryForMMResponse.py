#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AlimamaPrincipalExtendInfo import AlimamaPrincipalExtendInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenPrincipalQueryForMMResponse(AlipayModel):
    extend_info: Optional[AlimamaPrincipalExtendInfo] = None
    first_trade_id: Optional[str] = None
    principal_id: Optional[str] = None
    principal_name: Optional[str] = None
    principal_oid: Optional[str] = None
    principal_tag: Optional[str] = None
    second_trade_id: Optional[str] = None
    status: Optional[str] = None
    status_name: Optional[str] = None
