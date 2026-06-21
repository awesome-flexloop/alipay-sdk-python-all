#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentCommercialMerchantQueryModel(AlipayModel):
    login_open_id: Optional[str] = None
    login_user_id: Optional[str] = None
    owner_open_id: Optional[str] = None
    owner_user_id: Optional[str] = None
