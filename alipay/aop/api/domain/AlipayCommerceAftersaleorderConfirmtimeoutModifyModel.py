#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAftersaleorderConfirmtimeoutModifyModel(AlipayModel):
    aftersales_id: Optional[str] = None
    wait_user_confirm_timeout_expand_hour: Optional[str] = None
