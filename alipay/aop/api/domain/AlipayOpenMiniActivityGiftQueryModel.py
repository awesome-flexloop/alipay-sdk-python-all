#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniActivityGiftQueryModel(AlipayModel):
    template_id: Optional[str] = None
    voucher_jump_type: Optional[str] = None
