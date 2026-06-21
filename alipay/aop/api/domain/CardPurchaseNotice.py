#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardPurchaseNotice(AlipayModel):
    max_users_options: Optional[str] = None
    max_users_value: Optional[str] = None
    reserve_rules_options: Optional[str] = None
    reserve_rules_value: Optional[str] = None
    target_users_options: Optional[str] = None
