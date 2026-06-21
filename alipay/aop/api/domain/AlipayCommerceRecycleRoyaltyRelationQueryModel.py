#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleRoyaltyRelationQueryModel(AlipayModel):
    bind_role_ids: Optional[str] = None
    bind_role_login_ids: Optional[str] = None
    bind_role_open_ids: Optional[str] = None
    bind_role_type: Optional[str] = None
