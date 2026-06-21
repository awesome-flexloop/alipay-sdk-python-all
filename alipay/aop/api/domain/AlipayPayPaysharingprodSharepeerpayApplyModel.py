#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SharePeerPaySecurityInfo import SharePeerPaySecurityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayPaysharingprodSharepeerpayApplyModel(AlipayModel):
    alipay_applyer_id: Optional[str] = None
    alipay_trade_no: Optional[str] = None
    applyer_open_id: Optional[str] = None
    external_user_token: Optional[str] = None
    security_info: Optional[SharePeerPaySecurityInfo] = None
