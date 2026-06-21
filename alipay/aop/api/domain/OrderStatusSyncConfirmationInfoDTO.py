#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderStatusSyncConfirmationInfoDTO(AlipayModel):
    confirm_num: Optional[str] = None
    confirm_result: Optional[str] = None
    fail_code: Optional[str] = None
    fail_reason: Optional[str] = None
    instant_confirm: Optional[str] = None
