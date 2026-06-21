#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConfirmationInfoDTO(AlipayModel):
    confirm_num: Optional[str] = None
    confirm_result: Optional[str] = None
    confirm_time: Optional[str] = None
    instant_confirm: Optional[str] = None
