#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationDistributionFlowPreconsultModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    encrypted_mobile: Optional[str] = None
    item_id: Optional[str] = None
    mobile: Optional[str] = None
    open_id: Optional[str] = None
    request_id: Optional[str] = None
    target_account: Optional[str] = None
