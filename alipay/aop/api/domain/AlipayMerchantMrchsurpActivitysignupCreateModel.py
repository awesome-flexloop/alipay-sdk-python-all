#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantMrchsurpActivitysignupCreateModel(AlipayModel):
    activity_code: Optional[str] = None
    umid_token: Optional[str] = None
    user_id: Optional[str] = None
