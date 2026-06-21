#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FlowSigner(AlipayModel):
    org_third_party_user_id: Optional[str] = None
    sign_status: Optional[str] = None
    signer_account_type: Optional[str] = None
    third_party_user_id: Optional[str] = None
