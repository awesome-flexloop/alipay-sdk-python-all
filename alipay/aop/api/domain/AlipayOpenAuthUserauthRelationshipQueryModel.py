#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAuthUserauthRelationshipQueryModel(AlipayModel):
    open_id: Optional[str] = None
    scopes: Optional[str] = None
    user_id: Optional[str] = None
