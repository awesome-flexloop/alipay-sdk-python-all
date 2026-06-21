#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationCarservicesaastldcAuthenticationQueryModel(AlipayModel):
    auth_type: Optional[str] = None
    callback_url: Optional[str] = None
    id_card: Optional[str] = None
