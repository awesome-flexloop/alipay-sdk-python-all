#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdAccountPrincipalInfoResponse(AlipayModel):
    alipay_account: Optional[str] = None
    alipay_oid: Optional[str] = None
    first_trade_id: Optional[str] = None
    first_trade_name: Optional[str] = None
    gmt_create: Optional[str] = None
    principal_id: Optional[str] = None
    principal_name: Optional[str] = None
    second_trade_id: Optional[str] = None
    second_trade_name: Optional[str] = None
    status: Optional[str] = None
    status_name: Optional[str] = None
